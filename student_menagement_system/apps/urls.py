
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',views.login_view,name='login'),
    path('1', views.base, name="index"),
    path('register/student/', views.student_register, name='student_register'),
    path('register/teacher/', views.teacher_register, name='teacher_register'),
    path('logout',views.logout_view,name='logout'),
    
    path('studentall', views.student_all, name="studentall"),
    path('student/<int:pk>/', views.student, name="student"),
    path('student_create/', views.student_create, name="student_create"),
    path('student_update/<int:pk>/', views.student_update, name="student_update"),
    path('student_delete/<int:pk>/', views.student_delete, name="student_delete"),
    
    path("mark/student/<int:pk>/", views.mark_list, name="mark"),
    
    path('teacherall',views.teacher_all,name='teacherall'),
    path('teacher/<int:pk>/', views.teacher, name="teacher"),
    path('crateteacher/', views.crateteacher, name="crateteacher"),
    path('delete_teacher/<int:pk>/', views.delete_teacher, name="delete_teacher"),
    path('update_teacher/<int:pk>/', views.update_teacher, name="update_teacher"),
    
    path('class',views.classes,name='class'),
    path('classslt',views.classslt,name='classslt'),
    path('classupdate/<int:pk>/', views.classupdate, name='classupdate'),
    # urls.py
    path('class/<slug:slug>/', views.class_videos, name='class_videos')




]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
