from django.contrib import admin
from django.urls import path, include
from main.views import view_all_tasks, delete_task, edit_task, addtask

app_name = 'main'

urlpatterns = [
    path("", view_all_tasks, name='view_all_tasks'),
    path("delete/<int:id>", delete_task, name='delete_task'),
    path("edit/<int:id>", edit_task, name='edit_task'),
    path('addtask/', addtask, name='addtask'),
]