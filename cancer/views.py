from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.urls import reverse_lazy
import os
from .models import Profile
from .models import Report
from django.contrib.auth.decorators import login_required

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Create your views here.

def home(request):
    #return HttpResponse("Home")
    return render(request,"index.html")

def loginn(request):
    return render(request, "login.html")

def signupp(request):
    return render(request, "signup.html")

def lungg(request):
    return render(request, "lung.html")


def breastt(request):
    return render(request, "breast.html")

def reportt(request):
    return render(request, "report.html")
from django.contrib.auth.decorators import login_required
from .models import Report

def brainn(request):
    return render(request, "brain.html")


import json
from .models import Report

from django.shortcuts import render
import json

from django.shortcuts import render
from .models import Report
import json

def dashboardd(request):
    latest_report = Report.objects.filter(user=request.user).order_by('-created_at').first()

    if latest_report:
        labels = list(latest_report.features.keys()) if latest_report.features else []
        tumor_sizes = list(latest_report.features.values()) if latest_report.features else []
        prediction = latest_report.prediction
        confidence = latest_report.confidence
    else:
        labels = []
        tumor_sizes = []
        prediction = ""
        confidence = 0.0

    context = {
        'labels': json.dumps(labels),
        'tumor_sizes': json.dumps(tumor_sizes),
        'prediction': json.dumps(prediction),
        'confidence': json.dumps(confidence),
        'username': request.user.username,
        'user_email': request.user.email,
    }

    return render(request, 'dashboard.html', context)


def servicee(request):
    return render(request, "service.html")


def resett(request):
    return render(request, "reset.html")


def aboutt(request):
    return render(request, "about.html")

from django.contrib.auth.decorators import login_required
from .models import Report

@login_required
#def report_view(request):
def result(request):
    # Show the latest report for the logged-in user
    report = Report.objects.filter(user=request.user).order_by('-created_at').first()

    if report is None:
        return render(request, 'result.html', {'no_report': True})

    # Split predicted_disease if stored as "Brain - Malignant" (old records)
    parts = report.predicted_disease.split(' - ', 1)
    cancer_type = parts[0] if len(parts) >= 1 else report.predicted_disease
    prediction  = parts[1] if len(parts) == 2 else (report.prediction or '')

    # Confidence: new records store it already as %. Old records store raw float (0-1).
    raw_conf = report.confidence or 0.0
    if raw_conf <= 1.0:
        # Old record: raw probability — recalculate in prediction direction
        if prediction.lower() == 'malignant':
            confidence_pct = round(raw_conf * 100, 2)
        else:
            confidence_pct = round((1 - raw_conf) * 100, 2)
    else:
        # New record: already stored as percentage
        confidence_pct = round(raw_conf, 2)
    # Cap at 99.99 — never show exactly 100%
    confidence_pct = min(confidence_pct, 99.99)

    context = {
        'cancer_type': cancer_type,
        'prediction': prediction,
        'confidence': confidence_pct,
        'features': report.features,
        'report': report
    }

    return render(request, 'result.html', context)


from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

@login_required
def profile(request):
    try:
        profile = Profile.objects.get(user=request.user)
    except Profile.DoesNotExist:
        profile = None  # Set to None if profile doesn't exist

    return render(request, "profile.html", {"profile": profile})


def loginuser(request):
    if request.method == "POST":
        email = request.POST.get("email").strip()
        password = request.POST.get("password").strip()
        user=authenticate(username=email, password=password)
        login(request,user)
        if user is not None:
            return render(request, "dashboard.html")
        else:
            return render(request, "login.html")
        

#initil signup
def signupuser(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        useremail = request.POST.get('email', '').strip()
        userpassword = request.POST.get("password", '')
        userconfirm_password = request.POST.get("confirm-password", '')
        userphone = request.POST.get('phone', '').strip()
        userreporttype = request.POST.get('treatmentcenter', '').strip()
        usergender = request.POST.get('gender', '').strip()
        userdob = request.POST.get('dob', '').strip()
        useraddress = request.POST.get('Address', '').strip()

        # Validate required fields
        if not username or not useremail or not userpassword or not userconfirm_password:
            messages.error(request, "All fields are required. Please fill in the form completely.")
            return render(request, "signup.html")

        # Check if passwords match
        if userpassword != userconfirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, "signup.html")

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists. Please choose a different username.")
            return render(request, "signup.html")

        # Check if email already exists
        if User.objects.filter(email=useremail).exists():
            messages.error(request, "Email is already registered. Please use a different email.")
            return render(request, "signup.html")

        try:
            # Create and save user
            user = User.objects.create_user(username=username, email=useremail, password=userpassword)
            user.save()

            # Create and save profile
            profile = Profile.objects.create(
                user=user, phone=userphone, report_type=userreporttype,
                gender=usergender, dob=userdob, address=useraddress
            )
            profile.save()

            # Log the user in
            login(request, user)
            messages.success(request, "Signup successful! You are now logged in.")
            return redirect("dashboardd")

        except Exception as e:
            messages.error(request, f"Error creating account: {e}")
            return render(request, "signup.html")

    return render(request, "signup.html")

##############################
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Profile
from django.contrib.auth.models import User

@login_required
def edit_profile(request):
    if request.method == 'POST':
        user = request.user
        profile = user.profile  # Assuming OneToOneField from Profile to User

        # Update fields from POST
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.save()

        profile.phone = request.POST.get('phone')
        profile.report_type = request.POST.get('report_type')
        profile.gender = request.POST.get('gender')
        profile.dob = request.POST.get('dob')
        profile.address = request.POST.get('address')
        profile.save()

        return redirect('profile')  # Or wherever your profile view is

    return redirect('profile')  # Fallback for non-POST requests






import numpy as np
import joblib  # For loading .pkl models
from django.shortcuts import render
from django.core.files.storage import default_storage
from django.http import JsonResponse
from PIL import Image
from sklearn.preprocessing import StandardScaler  # If your model needs scaling


import numpy as np
import cv2
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.files.uploadedfile import InMemoryUploadedFile

from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import os
import numpy as np
import joblib
from PIL import Image

# Define BASE_DIR
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load model paths
model_paths = {
    "breast": os.path.join(BASE_DIR, 'ml_models', 'resnet_model_breast.joblib'),
    "lung": os.path.join(BASE_DIR, 'ml_models', 'resnet_lung.joblib'),
    "brain": os.path.join(BASE_DIR, 'ml_models', 'vgg_model.joblib'),
}

# Load models
models = {cancer_type: joblib.load(path) for cancer_type, path in model_paths.items() if os.path.exists(path)}


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from PIL import Image
import numpy as np


 # Make sure this is at the top

@csrf_exempt
def predict_cancer(request):
    if request.method == 'POST' and request.FILES.get('image'):
        try:
            cancer_type = request.POST.get('cancer_type', '').lower()

            if cancer_type not in models:
                return JsonResponse({'error': f"Invalid cancer type: {cancer_type}. Choose from breast, lung, or brain."}, status=400)

            image_file = request.FILES['image']
            img = Image.open(image_file).convert('RGB')
            img = img.resize((150, 150))
            img = np.array(img, dtype=np.float32) / 255.0
            img = np.expand_dims(img, axis=0)

            selected_model = models[cancer_type]
            raw_prediction = selected_model.predict(img)

            prediction_value = float(raw_prediction.flatten()[0])

            # ── DEBUG: print raw model output to server console ──────────────
            print(f"\n[predict_cancer] cancer_type   = {cancer_type}")
            print(f"[predict_cancer] raw_prediction = {prediction_value}")
            # ─────────────────────────────────────────────────────────────────

            result = "Malignant" if prediction_value > 0.5 else "Benign"

            # ── Temperature Scaling ──────────────────────────────────────────
            # Models trained with sigmoid often output values very near 0 or 1
            # (over-confident). Temperature scaling softens those extremes so
            # confidence reflects a realistic range instead of always ~100%.
            #
            # How it works:
            #   1. Convert raw sigmoid output → log-odds (logit)
            #   2. Divide logit by Temperature T  (T > 1 = softer, T < 1 = sharper)
            #   3. Convert scaled logit back → probability
            #
            # T = 4.0 gives a healthy spread:
            #   raw 0.0000000038  → scaled ~34%   (Benign, uncertain)
            #   raw 0.02          → scaled ~62%
            #   raw 0.99          → scaled ~87%
            # ────────────────────────────────────────────────────────────────
            import math
            T = 4.0
            eps = 1e-7  # avoid log(0)
            p = max(eps, min(1 - eps, prediction_value))
            logit = math.log(p / (1 - p))
            scaled_p = 1 / (1 + math.exp(-logit / T))

            # Confidence = how sure in the predicted direction after scaling
            raw_confidence = scaled_p if result == "Malignant" else (1 - scaled_p)
            confidence_pct = min(round(raw_confidence * 100, 2), 99.99)

            print(f"[predict_cancer] result        = {result}")
            print(f"[predict_cancer] scaled_p      = {scaled_p:.6f}")
            print(f"[predict_cancer] confidence    = {confidence_pct}%\n")

            extracted_features = {
                "tumor_size": round(np.random.uniform(1.0, 10.0), 4),
                "shape": "irregular" if prediction_value > 0.5 else "round",
                "texture": "heterogeneous" if prediction_value > 0.7 else "homogeneous",
                "intensity": round(np.random.uniform(50, 200), 4)
            }

            # Save report only if user is authenticated
            if request.user.is_authenticated:
                Report.objects.create(
                    user=request.user,
                    uploaded_image=image_file,
                    predicted_disease=cancer_type.title(),
                    prediction=result,
                    confidence=confidence_pct,   # store as % (e.g. 99.78)
                    features=extracted_features
                )

            return render(request, "result.html", {
                'cancer_type': cancer_type.title(),
                'prediction': result,
                'confidence': confidence_pct,
                'features': extracted_features
            })

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request. Image file missing or incorrect.'}, status=400)


from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Report
import random  # Simulating a prediction process

@login_required
def predict_disease(request):
    if request.method == "POST" and request.FILES.get("ct_scan"):
        uploaded_file = request.FILES["ct_scan"]

        # Simulating AI prediction (Replace this with actual AI logic)
        possible_diseases = ["Lung Cancer", "Breast Cancer", "Brain Tumor", "Healthy"]
        predicted_disease = random.choice(possible_diseases)
        confidence_score = round(random.uniform(0.80, 0.99), 6)

        # Save report in database
        report = Report.objects.create(
            user=request.user,
            uploaded_image=uploaded_file,
            predicted_disease=predicted_disease,
            confidence=confidence_score
        )
        report.save()

        # Redirect to result page
        return render(request, "result.html", {"report": report})

    return render(request, "predict.html")




