"""website URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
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
from django.urls import path, re_path
from main.views import show_pie, draw_pie
from student.views import speech_to_text
from teacher.views import chart_data, IndexView
# from student.views import user_input

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('member_info/', show_member_info),
    # 輸入 main
    path('segmentation/', show_pie),
    path('pie/', draw_pie),
    # path('login/', user_input)
    # path('user/', InputCreateView.as_view(), name='input'),
    path('chart-data/', chart_data),
    path('', IndexView.as_view()),
    path('std', speech_to_text)
    
]
