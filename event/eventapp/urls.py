from django.contrib import admin
from django.urls import path
from.views import Register,Login,reset,blood_donor,Request_blood
urlpatterns=[
    path("register/",Register.as_view(),name='register'),
    path("login/",Login.as_view(),name='login'),
    path("reset/<int:s>/",reset.as_view(),name='reset'),
    path("donor/",blood_donor.as_view(),name='donor'),
    path("request/",Request_blood.as_view(),name='request')    
]