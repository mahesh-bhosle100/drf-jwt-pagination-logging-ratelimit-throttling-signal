
from django.urls import path
from .views import register, login, protected ,about

urlpatterns = [
    path('register/', register),
    path('login/', login),
    path('protected/', protected),
    path("about/" ,about),
    
    
    

]
