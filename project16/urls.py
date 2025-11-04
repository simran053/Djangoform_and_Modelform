"""
URL configuration for project16 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('insert_topic_by_djForm/',insert_topic_by_djForm, name='insert_topic_by_djForm'),
    path('insert_webpage_by_djform/',insert_webpage_by_djform, name='insert_webpage_by_djform'),
    path('insert_accessrecord_by_djForm/',insert_accessrecord_by_djForm, name='insert_accessrecord_by_djForm'),
    path('insert_topic_by_modelform/',insert_topic_by_modelform, name='insert_topic_by_modelform'),
    path('insert_webpage_by_modelform/',insert_webpage_by_modelform,name='insert_webpage_by_modelform'),
    path('insert_accessrecord_by_modelform/',insert_accessrecord_by_modelform,name='insert_accessrecord_by_modelform')
]
