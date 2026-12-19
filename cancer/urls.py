from django.contrib import admin
from django.urls import path
from . import views
#from .views import predict
from .views import predict_cancer
from django.conf import settings
from django.conf.urls.static import static
from .views import resett
from django.urls import path, include
from django.contrib.auth import views as auth_views
from .views import predict_disease
from .views import edit_profile



urlpatterns = [
    path('', views.home, name='home'),
    path("login", views.loginn, name='loginn'),
    path("loginuser", views.loginuser, name='loginuseRr'),  
    path("dashboard", views.dashboardd, name='dashboardd'),  
    path('signup', views.signupp, name='signupp'),
    path("signupuser", views.signupuser, name='signupuserr'),
    path("lung", views.lungg, name='lungg'),
    path("breast", views.breastt, name='breastt'),
    path("brain", views.brainn, name='brain'),
    path("service", views.servicee, name='servicee'),
    path("reset", views.resett, name='resett'),
    path("result", views.result, name='result'),
    path("report", views.reportt, name='reportt'),
    path("profile", views.profile, name='profile'),
    
    path("about", views.aboutt, name='aboutt'),
    path('admin/', admin.site.urls),
    #path('predict/', predict, name='predict'),
    path('predict_cancer/', views.predict_cancer, name='predict_cancer'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('edit-profile/', edit_profile, name='edit_profile'),
   
    path("predict/", predict_disease, name="predict_disease"),
    
    
]


