from django import forms
from .models import HidhamaaQabame, EeruuGalmeeWorkflow

class HidhamaaQabameForm(forms.ModelForm):
    class Meta:
        model = HidhamaaQabame
        fields = ['guutummaa_maqaa', 'lakkoofsa_id', 'seenaa_fi_sababa_toonannoo', 'suuraa_hidhamaa']
        widgets = {
            'guutummaa_maqaa': forms.TextInput(attrs={'class': 'form-control'}),
            'lakkoofsa_id': forms.TextInput(attrs={'class': 'form-control'}),
            'seenaa_fi_sababa_toonannoo': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }

class EeruuWorkflowForm(forms.ModelForm):
    class Meta:
        model = EeruuGalmeeWorkflow
        fields = [
            'kutaa', 'maqaa_eeruu_kennaa', 'saala', 'umurii', 'sad_barnootaa', 
            'sabummaa', 'lamummaa', 'amantaa', 'hojii', 'naannoo', 'godina', 
            'aanaa', 'magaalaa', 'ganda', 'lakk_manaa', 'lakk_bilbilaa', 
            'gosa_yakkaa', 'guyyaa_raawwate', 'saaa_raawwate', 
            'iddoo_godina', 'iddoo_aanaa', 'iddoo_ganda', 'iddoo_addaa', 
            'haala_raawwii_yakkichaa', 'ragaa_namootaa', 'ragaa_teeknikaa', 
            'shakamtoota', 'faayila_eeruu'
        ]
        widgets = {
            'kutaa': forms.Select(attrs={'class': 'form-control'}),
            'maqaa_eeruu_kennaa': forms.TextInput(attrs={'class': 'form-control'}),
            'saala': forms.TextInput(attrs={'class': 'form-control'}),
            'umurii': forms.TextInput(attrs={'class': 'form-control'}),
            'sad_barnootaa': forms.TextInput(attrs={'class': 'form-control'}),
            'sabummaa': forms.TextInput(attrs={'class': 'form-control'}),
            'lamummaa': forms.TextInput(attrs={'class': 'form-control'}),
            'amantaa': forms.TextInput(attrs={'class': 'form-control'}),
            'hojii': forms.TextInput(attrs={'class': 'form-control'}),
            'naannoo': forms.TextInput(attrs={'class': 'form-control'}),
            'godina': forms.TextInput(attrs={'class': 'form-control'}),
            'aanaa': forms.TextInput(attrs={'class': 'form-control'}),
            'magaalaa': forms.TextInput(attrs={'class': 'form-control'}),
            'ganda': forms.TextInput(attrs={'class': 'form-control'}),
            'lakk_manaa': forms.TextInput(attrs={'class': 'form-control'}),
            'lakk_bilbilaa': forms.TextInput(attrs={'class': 'form-control'}),
            'gosa_yakkaa': forms.TextInput(attrs={'class': 'form-control'}),
            'guyyaa_raawwate': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'saaa_raawwate': forms.TextInput(attrs={'class': 'form-control'}),
            'iddoo_godina': forms.TextInput(attrs={'class': 'form-control'}),
            'iddoo_aanaa': forms.TextInput(attrs={'class': 'form-control'}),
            'iddoo_ganda': forms.TextInput(attrs={'class': 'form-control'}),
            'iddoo_addaa': forms.TextInput(attrs={'class': 'form-control'}),
            'haala_raawwii_yakkichaa': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'ragaa_namootaa': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'ragaa_teeknikaa': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'shakamtoota': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
