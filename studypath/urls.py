"""
URL configuration for planing project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from django.shortcuts import render
from . import views

urlpatterns = [
    path('', views.intro,name='intro'),
    path('login/', views.login,name='login'),
    path('register/', views.register,name='register'),
    path('home/',views.home,name='home'),
    path('forgot/',views.forgot,name='forgot'),
    path('feature/',views.feature,name='feature'),
    path('about/',views.about,name='about'),
    path('timetable/',views.timetable,name='timetable'),
    path('timetable_result/',views.timetable_result,name='timetable_result'),
    path('time/',views.time,name='time'),
    path('progress/',views.progress,name='progress'),
]
