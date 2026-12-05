from django.urls import path
from core.views import (
    dashboard,
    galmee_erguu,
    galmee_ilaaluu_action,
    dms_add_file,
    backup_system,
    custom_logout,
    hidhamaa_galchu,
    eeruu_workflow_action,
    eeruu_form_view,
)

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('galmee-erguu/', galmee_erguu, name='galmee_erguu'),
    path('galmee-action/<int:pk>/', galmee_ilaaluu_action, name='galmee_ilaaluu_action'),
    path('dms-add/', dms_add_file, name='dms_add_file'),
    path('logout/', custom_logout, name='logout'),
    path('backup-system/', backup_system, name='backup_system'),
    path('hidhamaa-galchu/', hidhamaa_galchu, name='hidhamaa_galchu'),
    path('eeruu-workflow-action/<int:pk>/', eeruu_workflow_action, name='eeruu_workflow_action'),
    path('eeruu-form/', eeruu_form_view, name='eeruu_form_view'),
    path('eeruu-save-action/', eeruu_form_view, name='eeruu_save_action'),
]
