from django.urls import path
from . import views

urlpatterns=[
    path('view_teachers/',views.view_teachers,name='view_teachers'),
    path('add_teacher/', views.add_teacher, name='add_teacher'),
]