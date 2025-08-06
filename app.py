from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file
import os
import sqlite3
# Allow HTTP for local development
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'
import json
import hashlib
from datetime import datetime
import zipfile
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
import pandas as pd
import requests
from pathlib import Path
import shutil
import sys

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Configuration - Add userinfo scope
SCOPES = [
    'https://www.googleapis.com/auth/classroom.courses.readonly',
    'https://www.googleapis.com/auth/classroom.student-submissions.students.readonly',
    'https://www.googleapis.com/auth/classroom.rosters.readonly',
    'https://www.googleapis.com/auth/drive.readonly',
    'https://www.googleapis.com/auth/userinfo.email',
    'https://www.googleapis.com/auth/userinfo.profile'
]

CLIENT_SECRETS_FILE = "credentials.json"
REDIRECT_URI = "http://localhost:5000/callback"

# Database setup
def init_db():
    conn = sqlite3.connect('classroom_app.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            credentials TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Courses table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id TEXT PRIMARY KEY,
            user_email TEXT,
            name TEXT,
            section TEXT,
            description TEXT,
            state TEXT,
            creation_time TEXT,
            update_time TEXT,
            FOREIGN KEY (user_email) REFERENCES users (email)
        )
    ''')
    
    # Operations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS operations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_email TEXT,
            course_id TEXT,
            operation_type TEXT,
            folder_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_email) REFERENCES users (email)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

def get_db_connection():
    conn = sqlite3.connect('classroom_app.db')
    conn.row_factory = sqlite3.Row
    return conn

def create_folders():
    """Create necessary folders if they don't exist"""
    folders = ['courses', 'temp', 'static', 'templates']
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

def get_google_service(credentials, service_name, version):
    """Get Google API service"""
    try:
        service = build(service_name, version, credentials=credentials)
        return service
    except Exception as e:
        print(f"Error creating {service_name} service: {e}")
        return None

def safe_filename(filename):
    """Make filename safe for filesystem"""
    return "".join(c for c in filename if c.isalnum() or c in (' ', '-', '_', '.')).rstrip()

def download_file_from_drive(drive_service, file_id, filepath):
    """Download file from Google Drive"""
    try:
        # Get file metadata
        file_metadata = drive_service.files().get(fileId=file_id).execute()
        file_name = safe_filename(file_metadata['name'])
        
        # Check if it's a Google Workspace file
        if file_metadata['mimeType'].startswith('application/vnd.google-apps'):
            # Export Google Workspace files
            if 'document' in file_metadata['mimeType']:
                export_mime = 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'
                file_name += '.docx'
            elif 'spreadsheet' in file_metadata['mimeType']:
                export_mime = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
                file_name += '.xlsx'
            elif 'presentation' in file_metadata['mimeType']:
                export_mime = 'application/vnd.openxmlformats-officedocument.presentationml.presentation'
                file_name += '.pptx'   
            else:
                export_mime = 'application/pdf'
                file_name += '.pdf'
            
            content = drive_service.files().export(fileId=file_id, mimeType=export_mime).execute()
        else:
            # Regular file - download
            content = drive_service.files().get_media(fileId=file_id).execute()
        
        # Save file
        final_path = os.path.join(filepath, file_name)
        with open(final_path, 'wb') as f:
            f.write(content)
        
        print(f"Successfully downloaded: {file_name}")
        return True
    except Exception as e:
        print(f"Error downloading file {file_id}: {e}")
        return False

def create_excel_report(course_name, course_id, assignments_data, students_data):
    """Create comprehensive Excel report for course"""
    try:
        if not students_data:
            print("No students data available for Excel report")
            return None
            
        # Create DataFrame
        df_data = {}
        
        # Add student information as first columns
        student_emails = []
        student_names = []
        
        for student in students_data:
            # Handle different possible structures for student data
            if 'profile' in student:
                profile = student['profile']
                email = profile.get('emailAddress', 'No Email')
                
                # Handle name structure
                name_info = profile.get('name', {})
                if isinstance(name_info, dict):
                    full_name = name_info.get('fullName', 'Unknown Student')
                else:
                    full_name = str(name_info) if name_info else 'Unknown Student'
            else:
                email = 'No Email'
                full_name = 'Unknown Student'
            
            student_emails.append(email)
            student_names.append(full_name)
        
        df_data['Student Name'] = student_names
        df_data['Student Email'] = student_emails
        
        # Add assignment columns
        for assignment in assignments_data:
            assignment_title = safe_filename(assignment.get('title', 'Untitled Assignment'))
            assignment_submissions = assignment.get('submissions', [])
            
            # Create submission data for each student
            submission_column = []
            for student in students_data:
                student_id = student.get('userId', '')
                
                # Find submission for this student
                student_submission = None
                for submission in assignment_submissions:
                    if submission.get('userId') == student_id:
                        student_submission = submission
                        break
                
                if student_submission and student_submission.get('assignmentSubmission'):
                    attachments = student_submission['assignmentSubmission'].get('attachments', [])
                    if attachments:
                        # Collect all submission links
                        links = []
                        for attachment in attachments:
                            if 'driveFile' in attachment:
                                drive_file = attachment['driveFile']
                                if 'id' in drive_file:
                                    links.append(f"https://drive.google.com/file/d/{drive_file['id']}/view")
                            elif 'link' in attachment:
                                link_info = attachment['link']
                                if 'url' in link_info:
                                    links.append(link_info['url'])
                        submission_column.append(' | '.join(links) if links else 'Nothing Submitted')
                    else:
                        submission_column.append('Nothing Submitted')
                else:
                    submission_column.append('Nothing Submitted')
            
            df_data[assignment_title] = submission_column
        
        # Create DataFrame and save to Excel
        df = pd.DataFrame(df_data)
        excel_path = f"courses/{safe_filename(course_name)}_report.xlsx"
        df.to_excel(excel_path, index=False)
        
        print(f"Excel report created: {excel_path}")
        return excel_path
    except Exception as e:
        print(f"Error creating Excel report: {e}")
        return None

@app.route('/')
def index():
    if 'user_email' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/login')
def login():
    try:
        flow = Flow.from_client_secrets_file(
            CLIENT_SECRETS_FILE,
            scopes=SCOPES,
            redirect_uri=REDIRECT_URI
        )
        
        authorization_url, state = flow.authorization_url(
            access_type='offline',
            include_granted_scopes='true',
            prompt='consent'  # Force consent to refresh scopes
        )
        
        session['state'] = state
        return redirect(authorization_url)
    except Exception as e:
        return jsonify({'error': f'Login error: {str(e)}'}), 500

@app.route('/callback')
def callback():
    try:
        # Get the authorization code from the callback
        code = request.args.get('code')
        if not code:
            return jsonify({'error': 'No authorization code received'}), 400
        
        print(f"Received code: {code[:20]}...")  # Debug log
        
        # Manual token exchange - this is more reliable
        with open(CLIENT_SECRETS_FILE, 'r') as f:
            client_config = json.load(f)
        
        client_id = client_config['web']['client_id']
        client_secret = client_config['web']['client_secret']
        
        # Exchange code for token directly
        token_url = 'https://oauth2.googleapis.com/token'
        token_data = {
            'code': code,
            'client_id': client_id,
            'client_secret': client_secret,
            'redirect_uri': REDIRECT_URI,
            'grant_type': 'authorization_code'
        }
        
        token_response = requests.post(token_url, data=token_data)
        token_json = token_response.json()
        
        if 'error' in token_json:
            return jsonify({'error': f'Token exchange error: {token_json.get("error", "Unknown error")}'}), 400
        
        print(f"Token response: {token_json}")  # Debug log
        
        # Create credentials object with proper configuration
        credentials = Credentials(
            token=token_json['access_token'],
            refresh_token=token_json.get('refresh_token'),
            token_uri='https://oauth2.googleapis.com/token',
            client_id=client_id,
            client_secret=client_secret,
            scopes=token_json.get('scope', '').split() or SCOPES
        )
        
        print("Created credentials object")  # Debug log
        
        # Get user info from Google Classroom instead of OAuth2 API
        try:
            classroom_service = build('classroom', 'v1', credentials=credentials)
            
            # Try to get user profile from Classroom
            profile = classroom_service.userProfiles().get(userId='me').execute()
            
            user_info = {
                'email': profile.get('emailAddress', 'unknown@example.com'),
                'name': profile.get('name', {}).get('fullName', 'Classroom User')
            }
            
            print(f"Got user info from Classroom: {user_info.get('email', 'unknown')}")  # Debug log
            
        except Exception as e:
            print(f"Classroom API failed: {e}")
            # Fallback - create a basic user record
            user_info = {
                'email': f'user_{datetime.now().strftime("%Y%m%d%H%M%S")}@example.com',
                'name': 'Classroom User'
            }
        
        # Save user to database
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO users (email, name, credentials)
            VALUES (?, ?, ?)
        ''', (
            user_info['email'],
            user_info['name'],
            credentials.to_json()
        ))
        
        conn.commit()
        conn.close()
        
        # Set session
        session['user_email'] = user_info['email']
        session['user_name'] = user_info['name']
        
        return redirect(url_for('dashboard'))
    except Exception as e:
        return jsonify({'error': f'Callback error: {str(e)}'}), 500

@app.route('/dashboard')
def dashboard():
    if 'user_email' not in session:
        return redirect(url_for('index'))
    
    try:
        # Get user credentials
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE email = ?',
            (session['user_email'],)
        ).fetchone()
        conn.close()
        
        if not user:
            return redirect(url_for('index'))
        
        # Load credentials and get courses
        credentials = Credentials.from_authorized_user_info(json.loads(user['credentials']))
        classroom_service = get_google_service(credentials, 'classroom', 'v1')
        
        if not classroom_service:
            return render_template('dashboard.html', courses=[], error="Failed to connect to Google Classroom")
        
        # Fetch courses
        courses_result = classroom_service.courses().list(teacherId='me', courseStates=['ACTIVE', 'ARCHIVED']).execute()
        courses = courses_result.get('courses', [])
        
        # Save courses to database
        conn = get_db_connection()
        for course in courses:
            conn.execute('''
                INSERT OR REPLACE INTO courses 
                (id, user_email, name, section, description, state, creation_time, update_time)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                course['id'],
                session['user_email'],
                course.get('name', ''),
                course.get('section', ''),
                course.get('description', ''),
                course.get('courseState', ''),
                course.get('creationTime', ''),
                course.get('updateTime', '')
            ))
        conn.commit()
        conn.close()
        
        return render_template('dashboard.html', courses=courses, user_name=session['user_name'])
        
    except Exception as e:
        return render_template('dashboard.html', courses=[], error=f"Error loading courses: {str(e)}")

@app.route('/course/<course_id>')
def course_view(course_id):
    if 'user_email' not in session:
        return redirect(url_for('index'))
    
    try:
        # Get user credentials
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE email = ?',
            (session['user_email'],)
        ).fetchone()
        
        course = conn.execute(
            'SELECT * FROM courses WHERE id = ? AND user_email = ?',
            (course_id, session['user_email'])
        ).fetchone()
        conn.close()
        
        if not user or not course:
            return redirect(url_for('dashboard'))
        
        # Load credentials and get coursework
        credentials = Credentials.from_authorized_user_info(json.loads(user['credentials']))
        classroom_service = get_google_service(credentials, 'classroom', 'v1')
        
        if not classroom_service:
            return render_template('course.html', coursework=[], course=course, error="Failed to connect to Google Classroom")
        
        # Fetch coursework
        coursework_result = classroom_service.courses().courseWork().list(courseId=course_id).execute()
        coursework = coursework_result.get('courseWork', [])
        
        return render_template('course.html', coursework=coursework, course=course)
        
    except Exception as e:
        return render_template('course.html', coursework=[], course=None, error=f"Error loading coursework: {str(e)}")

@app.route('/process_assignments', methods=['POST'])
def process_assignments():
    if 'user_email' not in session:
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        data = request.get_json()
        course_id = data.get('course_id')
        selected_assignments = data.get('assignments', [])
        
        # Get user credentials
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE email = ?',
            (session['user_email'],)
        ).fetchone()
        
        course = conn.execute(
            'SELECT * FROM courses WHERE id = ? AND user_email = ?',
            (course_id, session['user_email'])
        ).fetchone()
        conn.close()
        
        if not user or not course:
            return jsonify({'error': 'User or course not found'}), 404
        
        # Load credentials
        credentials = Credentials.from_authorized_user_info(json.loads(user['credentials']))
        classroom_service = get_google_service(credentials, 'classroom', 'v1')
        drive_service = get_google_service(credentials, 'drive', 'v3')
        
        if not classroom_service:
            return jsonify({'error': 'Failed to connect to Google Classroom'}), 500
        
        # Create main course folder
        course_name = safe_filename(course['name'])
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        
        # Check if folder exists and create numbered version
        base_folder = f"courses/{course_name}"
        folder_counter = 1
        final_folder = base_folder
        
        while os.path.exists(final_folder):
            folder_counter += 1
            final_folder = f"{base_folder}_{folder_counter}"
        
        os.makedirs(final_folder, exist_ok=True)
        print(f"Created main folder: {final_folder}")
        
        # Get students in course
        try:
            students_result = classroom_service.courses().students().list(courseId=course_id).execute()
            students = students_result.get('students', [])
            print(f"Found {len(students)} students in course")
        except Exception as e:
            print(f"Error getting students: {e}")
            students = []
        
        assignments_data = []
        
        # Process each selected assignment
        for assignment_id in selected_assignments:
            try:
                print(f"Processing assignment: {assignment_id}")
                
                # Get assignment details
                assignment = classroom_service.courses().courseWork().get(
                    courseId=course_id, id=assignment_id
                ).execute()
                
                assignment_title = safe_filename(assignment.get('title', 'Untitled Assignment'))
                assignment_folder = os.path.join(final_folder, assignment_title)
                os.makedirs(assignment_folder, exist_ok=True)
                print(f"Created assignment folder: {assignment_folder}")
                
                # Create instructions folder
                instructions_folder = os.path.join(assignment_folder, 'Instructions')
                os.makedirs(instructions_folder, exist_ok=True)
                
                # Save assignment description
                if assignment.get('description'):
                    desc_file = os.path.join(instructions_folder, 'description.txt')
                    with open(desc_file, 'w', encoding='utf-8') as f:
                        f.write(assignment['description'])
                    print(f"Saved description to: {desc_file}")
                
                # Download materials
                materials = assignment.get('materials', [])
                print(f"Found {len(materials)} materials for assignment")
                
                for i, material in enumerate(materials):
                    try:
                        if 'driveFile' in material and drive_service:
                            drive_file = material['driveFile']
                            if 'id' in drive_file:
                                file_id = drive_file['id']
                                print(f"Downloading material file ID: {file_id}")
                                download_file_from_drive(drive_service, file_id, instructions_folder)
                            else:
                                print(f"Drive file missing ID: {drive_file}")
                        
                        elif 'link' in material:
                            # Save link
                            link_info = material['link']
                            link_file = os.path.join(instructions_folder, 'links.txt')
                            with open(link_file, 'a', encoding='utf-8') as f:
                                title = link_info.get('title', f'Link {i+1}')
                                url = link_info.get('url', 'No URL')
                                f.write(f"{title}: {url}\n")
                            print(f"Saved link: {title}")
                        
                    except Exception as me:
                        print(f"Error processing material {i}: {me}")
                        continue
                
                # Create submissions folder
                submissions_folder = os.path.join(assignment_folder, 'Student_Submissions')
                os.makedirs(submissions_folder, exist_ok=True)
                print(f"Created submissions folder: {submissions_folder}")
                
                # Get submissions
                try:
                    submissions_result = classroom_service.courses().courseWork().studentSubmissions().list(
                        courseId=course_id, courseWorkId=assignment_id
                    ).execute()
                    submissions = submissions_result.get('studentSubmissions', [])
                    print(f"Found {len(submissions)} submissions for assignment")
                except Exception as e:
                    print(f"Error getting submissions: {e}")
                    submissions = []
                
                # DIAGNOSTIC INFO
                print(f"=== DIAGNOSTIC INFO ===")
                print(f"Total students found: {len(students)}")
                print(f"Total submissions found: {len(submissions)}")

                # Get all unique student IDs from submissions
                submission_student_ids = set()
                for submission in submissions:
                    if submission.get('userId'):
                        submission_student_ids.add(submission.get('userId'))

                print(f"Unique student IDs in submissions: {len(submission_student_ids)}")

                # Get all student IDs from students list
                students_list_ids = set()
                for student in students:
                    if student.get('userId'):
                        students_list_ids.add(student.get('userId'))

                print(f"Student IDs in students list: {len(students_list_ids)}")

                # Find missing students
                missing_student_ids = submission_student_ids - students_list_ids
                print(f"Missing student IDs: {len(missing_student_ids)}")
                if missing_student_ids:
                    print(f"Missing IDs: {list(missing_student_ids)[:5]}...")  # Show first 5

                # Show submission types
                submission_types = {}
                for submission in submissions:
                    state = submission.get('state', 'UNKNOWN')
                    submission_types[state] = submission_types.get(state, 0) + 1

                print(f"Submission states: {submission_types}")
                print(f"=== END DIAGNOSTIC ===\n")
                
                # Process each submission - FIXED VERSION
                for submission in submissions:
                    try:
                        if submission.get('assignmentSubmission'):
                            # Find student info
                            student_id = submission.get('userId', '')
                            student_info = None
                            
                            # Try to find student in the students list
                            for student in students:
                                if student.get('userId') == student_id:
                                    student_info = student
                                    break
                            
                            # If student not found in list, try to get student info directly from API
                            if not student_info and student_id:
                                try:
                                    print(f"Student not found in list, fetching directly for ID: {student_id}")
                                    student_profile = classroom_service.courses().students().get(
                                        courseId=course_id, 
                                        userId=student_id
                                    ).execute()
                                    
                                    # Add to students list for future use
                                    students.append(student_profile)
                                    student_info = student_profile
                                    print(f"Successfully fetched student info for: {student_profile.get('profile', {}).get('name', {}).get('fullName', 'Unknown')}")
                                    
                                except Exception as fetch_error:
                                    print(f"Could not fetch student info for {student_id}: {fetch_error}")
                                    # Create a fallback student folder
                                    student_folder_name = f"Unknown_Student_{student_id}"
                                    student_folder = os.path.join(submissions_folder, safe_filename(student_folder_name))
                                    os.makedirs(student_folder, exist_ok=True)
                                    
                                    # Process attachments even without student info
                                    attachments = submission['assignmentSubmission'].get('attachments', [])
                                    print(f"Processing {len(attachments)} attachments for unknown student {student_id}")
                                    
                                    for attachment in attachments:
                                        try:
                                            if 'driveFile' in attachment and drive_service:
                                                drive_file = attachment['driveFile']
                                                if 'id' in drive_file:
                                                    file_id = drive_file['id']
                                                    print(f"Downloading file ID: {file_id} for unknown student")
                                                    download_file_from_drive(drive_service, file_id, student_folder)
                                        except Exception as ae:
                                            print(f"Error downloading attachment for unknown student: {ae}")
                                            continue
                                    continue
                            
                            # Process submission with known student info
                            if student_info and 'profile' in student_info:
                                profile = student_info['profile']
                                
                                # Get student name and email safely
                                name_info = profile.get('name', {})
                                if isinstance(name_info, dict):
                                    student_name = safe_filename(name_info.get('fullName', 'Unknown Student'))
                                else:
                                    student_name = safe_filename(str(name_info) if name_info else 'Unknown Student')
                                
                                student_email = profile.get('emailAddress', 'no-email')
                                
                                # Handle case where email is missing
                                if not student_email or student_email == 'no-email':
                                    student_folder_name = f"{student_name}_{student_id}"
                                else:
                                    student_folder_name = f"{student_name}_{student_email}"
                                
                                student_folder = os.path.join(submissions_folder, safe_filename(student_folder_name))
                                os.makedirs(student_folder, exist_ok=True)
                                
                                # Process attachments
                                attachments = submission['assignmentSubmission'].get('attachments', [])
                                print(f"Processing {len(attachments)} attachments for {student_name}")
                                
                                for attachment in attachments:
                                    try:
                                        if 'driveFile' in attachment and drive_service:
                                            drive_file = attachment['driveFile']
                                            if 'id' in drive_file:
                                                file_id = drive_file['id']
                                                print(f"Downloading student file ID: {file_id}")
                                                download_file_from_drive(drive_service, file_id, student_folder)
                                        
                                    except Exception as ae:
                                        print(f"Error downloading student attachment: {ae}")
                                        continue
                            else:
                                print(f"Could not process submission for student ID: {student_id} - no profile data")
                        else:
                            print(f"Submission has no assignmentSubmission data: {submission.get('id', 'unknown')}")
                    
                    except Exception as se:
                        print(f"Error processing submission: {se}")
                        continue
                
                # Store assignment data for Excel report
                assignments_data.append({
                    'title': assignment_title,
                    'submissions': submissions
                })
                
                print(f"Completed processing assignment: {assignment_title}")
                
            except Exception as e:
                print(f"Error processing assignment {assignment_id}: {e}")
                continue
        
        # Create Excel report
        print("Creating Excel report...")
        excel_path = create_excel_report(course_name, course_id, assignments_data, students)
        if excel_path:
            # Move Excel to course folder
            final_excel_path = os.path.join(final_folder, f"{course_name}_report.xlsx")
            try:
                shutil.move(excel_path, final_excel_path)
                print(f"Excel report moved to: {final_excel_path}")
            except Exception as e:
                print(f"Error moving Excel file: {e}")
        
        # Save operation to database
        conn = get_db_connection()
        conn.execute('''
            INSERT INTO operations (user_email, course_id, operation_type, folder_path)
            VALUES (?, ?, ?, ?)
        ''', (session['user_email'], course_id, 'download', final_folder))
        conn.commit()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': f'Successfully processed {len(selected_assignments)} assignments',
            'folder_path': final_folder
        })
        
    except Exception as e:
        print(f"Main processing error: {e}")
        return jsonify({'error': f'Processing error: {str(e)}'}), 500

@app.route('/open_folder', methods=['POST'])
def open_folder():
    try:
        data = request.get_json()
        folder_path = data.get('folder_path')
        
        if folder_path and os.path.exists(folder_path):
            # Open folder in file explorer
            if os.name == 'nt':  # Windows
                os.startfile(folder_path)
            elif os.name == 'posix':  # macOS and Linux
                os.system(f'open "{folder_path}"' if sys.platform == 'darwin' else f'xdg-open "{folder_path}"')
            
            return jsonify({'success': True})
        else:
            return jsonify({'error': 'Folder not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Error opening folder: {str(e)}'}), 500

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    create_folders()
    app.run(debug=False, host='0.0.0.0', port=5000, threaded=True)