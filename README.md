Cancure - Cancer Detection Web App

Cancure is a Django-based web application that uses deep learning models to detect Breast, Lung, and Brain cancer from medical scan images. Users can log in, upload diagnostic images, and get instant screening results along with a downloadable report.

What It Does

• Supports image classification for three cancer types: Breast, Lung, and Brain cancer using CNN architectures (ResNet and VGG).
• Includes user login/signup, scan upload interface, and a report history section to view past results.
• Built with a Python/Django backend connected to trained deep learning models for image preprocessing and prediction.

Tech Stack

• Backend: Python, Django, SQLite
• Deep Learning: TensorFlow, Keras, ResNet, VGG, OpenCV, NumPy
• Frontend: HTML, CSS, JavaScript

Folder Overview

• cancer/ - ML prediction logic and model integration
• cancure/ - Django project settings and URL routing
• template/ - HTML pages for dashboard, upload, login, and reports
• static/ - CSS, JS, and media assets
• manage.py - Django command-line runner

Setup & Run Locally

1. Clone the repository:bash
git clone https://github.com/210111006/Cancure-Ai-Driven-Cancer-Detection-System.git
cd Cancure-Ai-Driven-Cancer-Detection-System
Use code with caution.
2. Install the required libraries:bash
pip install django tensorflow opencv-python numpy joblib
Use code with caution.
3. Start the server:bash
python manage.py runserver
Use code with caution.
Open http://127.0.0.1:8000/ in your browser.
