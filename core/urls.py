
from django.contrib import admin
from django.urls import path,include
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path("" ,include("account.urls")),
    path('', include('profiles.urls')),
    path('', include('notes.urls')), 
    path('token/refresh/', TokenRefreshView.as_view()),
]
