from django.contrib import admin
from .models import Dhaabbata, UserProfile, HidhamaaQabame, EeruuGalmeeWorkflow, Galmee, DmsGalmee

@admin.register(Dhaabbata)
class DhaabbataAdmin(admin.ModelAdmin):
    list_display = ('id', 'maqaa')

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'dhaabbata', 'gahee_hojii')
    list_filter = ('dhaabbata', 'gahee_hojii')

@admin.register(HidhamaaQabame)
class HidhamaaQabameAdmin(admin.ModelAdmin):
    list_display = ('guutummaa_maqaa', 'lakkoofsa_id', 'dhaabbata', 'guyyaa_galmaawe')

@admin.register(EeruuGalmeeWorkflow)
class EeruuGalmeeWorkflowAdmin(admin.ModelAdmin):
    list_display = ('mataduree_eeruu', 'kutaa', 'haala', 'lakkoofsa_galmee_mm')
    list_filter = ('haala', 'kutaa')

@admin.register(Galmee)
class GalmeeAdmin(admin.ModelAdmin):
    list_display = ('id', 'dhaabbata_erge', 'dhaabbata_fudhatu', 'kutaa', 'haala')

@admin.register(DmsGalmee)
class DmsGalmeeAdmin(admin.ModelAdmin):
    list_display = ('lakkoofsa_galmee', 'kutaa', 'dhaabbata')
