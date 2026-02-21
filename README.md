Resume Analyzer
Resume Analyzer is a Django-based web application that allows users to upload resumes, analyze them, and compare them against job requirements — helping job seekers and recruiters screen resumes efficiently.
This project includes separate Django apps for admin and resume handling, supports file upload, parsing, scoring, and stores uploaded resumes. 📄✨

🧠 Features
✔ Upload resumes in various formats (.pdf, .docx, .txt)
✔ Store and manage resumes with the Django admin interface
✔ Extract key information (skills, education, experience) from uploaded resumes
✔ Compare resume content with job descriptions
✔ Present analysis results and match scores
✔ Uses Django’s templating system for UI

🛠️ Tech Stack

Backend: Django (Python)
Frontend: HTML, CSS, JavaScript
Database: SQLite (default)
Resume parsing and analysis logic in Django views/models
Static/media file handling for uploads

📌 Usage
Navigate to the main page and upload resumes using the provided form
Enter or paste a job description for comparison
After analysis, view ranking/match scores and insights
Use the Django admin panel (/admin) to manage uploaded resumes

📁 Project Structure
Resume-Analyzer/
│── Admin_App/                # Django admin app
│── Resume_App/               # Resume upload & analysis app
│── Resume_Project/           # Django project settings & urls
│── media/resumes/            # Uploaded resumes stored here
│── static/assets/            # CSS/JS assets
│── templates/                # Frontend templates
│── db.sqlite3                # Default SQLite database
│── manage.py                 # Django management script
