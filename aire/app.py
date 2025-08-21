import json
import os
import firebase_admin
import secrets
from flask import Flask, render_template, request, jsonify, session
from firebase_admin import credentials, firestore, auth
from skill_extraction import process_resume  # Import the function from skill_extraction.py

app = Flask(__name__)

# Set up a secret key for session management
secret_key = secrets.token_hex(16)
app.secret_key = secret_key

# Initialize Firebase Admin
cred = credentials.Certificate("firebase_credentials_data.json")
firebase_admin.initialize_app(cred)

# Initialize Firestore
db = firestore.client()

# Define upload folder for storing resumes
UPLOAD_FOLDER = 'uploads/'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)  # Create the upload folder if it doesn't exist

# Set the upload folder and allowed file types
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['ALLOWED_EXTENSIONS'] = {'pdf', 'docx'}
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # Max file size: 10 MB

# Utility function to check allowed file types
# Define the allowed extensions


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# Define required skills for each job title
required_skills = {
    "Frontend Developer": ["HTML", "CSS", "JavaScript", "React", "Vue.js", "SASS", "TypeScript", "Node.js"],
    "Backend Developer": ["Node.js", "Express", "Python", "Django", "Flask", "Java", "Ruby on Rails", "MySQL", "PostgreSQL"],
    "Mechanical Engineer": ["CAD", "SolidWorks", "Thermodynamics", "Material Science", "FEM", "3D Modelling", "CFD", "Mechanical Design"],
    "Electrical Engineer": ["Circuit Design", "Signal Processing", "Microcontrollers", "VHDL", "Altium Designer", "Matlab", "Control Systems"],
    "Solution Architect": ["Cloud Solutions", "Microservices", "AWS", "Azure", "Enterprise Integration", "Docker", "Kubernetes", "API Design"],
    "Enterprise Architect": ["TOGAF", "IT Strategy", "Business Process Modeling", "Cloud Solutions", "Data Management", "Business Analysis"],
    "Cloud Architect": ["AWS", "Azure", "Google Cloud Platform", "CloudFormation", "Docker", "Kubernetes", "Terraform", "CI/CD"],
    "Cloud Engineer": ["AWS", "Azure", "Docker", "Kubernetes", "CI/CD", "Cloud Security", "VPC", "Linux Administration"],
    "UI Designer": ["HTML", "CSS", "JavaScript", "UI Design", "Wireframing", "Prototyping", "Figma", "Sketch", "Adobe XD"],
    "UX Designer": ["User Research", "User Testing", "Wireframing", "UI Design", "Prototyping", "Figma", "Adobe XD", "Sketch", "Interaction Design"],
    "DevOps Engineer": ["Docker", "Kubernetes", "AWS", "Terraform", "CI/CD", "Linux Administration", "Jenkins", "Ansible", "Git"],
    "Site Reliability Engineer": ["Linux", "Networking", "System Monitoring", "Kubernetes", "Docker", "Cloud Infrastructure", "Automation", "CI/CD"],
    "Data Scientist": ["Python", "Machine Learning", "SQL", "Deep Learning", "Pandas", "Scikit-Learn", "TensorFlow", "Data Visualization"],
    "Data Analyst": ["SQL", "Excel", "Python", "R", "Power BI", "Data Wrangling", "Data Cleaning", "Tableau", "Statistics"],
}

# Home route
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/index2')
def index2():
    # Get candidate_name and email from session or use default values
    candidate_name = session.get('candidate_name', 'Candidate')
    email = session.get('email', '')
    
    return render_template('index2.html', candidate_name=candidate_name, email=email)

@app.route('/set_session')
def set_session():
    session['candidate_name'] = 'John Doe'
    session['email'] = 'johndoe@example.com'
    return 'Session data set!'

# Feedback route
@app.route('/feedback')
def feedback():
    return render_template('feedback.html')

# Online class route
@app.route('/online_class')
def online_class():
    return render_template('online_class.html')

# Webinar route
@app.route('/webinar')
def webinar():
    return render_template('webinar.html')

# About route
@app.route('/about')
def about():
    return render_template('about.html')

# Login route
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        try:
            # Authenticate the user with Firebase Auth
            user = auth.get_user_by_email(email)

            # Fetch user data from Firestore
            user_doc = db.collection('users').document(user.uid).get()
            if user_doc.exists:
                full_name = user_doc.to_dict()['full_name']
                
                # Store user info in session
                session['full_name'] = full_name
                session['email'] = email  # Make sure this is being set
                
                app.logger.debug(f"Logged in successfully: {email}")
                return render_template('index.html')

            else:
                return jsonify({"message": "User not found"}), 404

        except Exception as e:
            return jsonify({"message": str(e)}), 400

    return render_template('login.html')

@app.route('/forgotpw')
def forgotpw():
    return render_template('forgotpw.html')

# Signup route
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        try:
            data = request.json
            full_name = data['full_name']
            username = data['username']
            email = data['email']
            gender = data['gender']
            password = data['password']

            # Basic validation (optional)
            if not email or not password or not full_name:
                return jsonify({"message": "Missing required fields"}), 400

            # Create a user in Firebase Authentication
            user = auth.create_user(
                email=email,
                password=password
            )

            # Store additional user data in Firestore
            db.collection('users').document(user.uid).set({
                'full_name': full_name,
                'username': username,
                'email': email,
                'gender': gender
            })

            # Store user info in session
            session['full_name'] = full_name
            session['email'] = email

            return jsonify({"message": "User created successfully"}), 201

        except Exception as e:
            return jsonify({"message": str(e)}), 400

    return render_template('signup.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    if request.method == 'POST':
        try:
            # Debugging: Check session data
            app.logger.debug("Current session: %s", session)

            # Extract user email from session
            user_email = session.get('email', '')
            if not user_email:
                return jsonify({"success": False, "message": "User not logged in"}), 403

            # Create filename based on email without domain
            email_username = user_email.split('@')[0]  # Gets part before @
            file_extension = resume.filename.rsplit('.', 1)[1].lower()  # Preserve original extension
            filename = f"{email_username}.{file_extension}"
            resume_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            
            # Save the uploaded resume
            resume.save(resume_path)
            app.logger.debug("File saved to: %s", resume_path)

            # Process the resume (extract skills)
            extracted_skills = process_resume(resume_path)
            app.logger.debug("Extracted skills: %s", extracted_skills)

            # Retrieve job title from the form data
            job_title = request.form.get('job_title', '')
            if not job_title or job_title not in required_skills:
                return jsonify({"success": False, "message": "Invalid job title"}), 400

            # Get required skills for the job
            required = required_skills.get(job_title, [])
            missing_skills = [skill for skill in required if skill not in extracted_skills]

            return jsonify({
                'success': True,
                'missingSkills': missing_skills
            })

        except Exception as e:
            app.logger.error("Error uploading resume: %s", str(e))
            return jsonify({"success": False, "message": f"Error uploading resume: {str(e)}"}), 400
    return jsonify({"success": False, "message": f"Error uploading resume: {str(e)}"}), 400

# Logout route
@app.route('/logout', methods=['POST'])
def logout():
    try:
        session.clear()  # Clear session data
        return jsonify(success=True, message="Logged out successfully")
    except Exception as e:
        return jsonify(success=False, message="Logout failed")

if __name__ == '__main__':
    app.run(debug=True)
