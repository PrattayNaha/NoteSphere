from django.urls import path, include
from django.contrib import admin
from . import views

urlpatterns = [
    path('NoteSphere/<str:username>/', views.index, name='index'),
    path('login/', views.user_login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('',views.user_login),
    path('logout/', views.user_logout, name='logout'),
    
    path('notes/new/', views.notes, name='note_form'),
    
    # path('ckeditor5/image_upload/', views.image_upload, name='ckeditor5_image_upload'),
    
    path("notes/", views.note_list, name="note_list"),
    path("notes/<str:page_type>/", views.note_list, name = "note_list_by_type"),
    path("notes/edit/<int:note_id>/", views.notes, name = "note_edit"),
]