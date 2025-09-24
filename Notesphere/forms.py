from django import forms
from .models import Note
from django_ckeditor_5.widgets import CKEditor5Widget

class EmailAuthentication(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'placeholder':'email'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'password'}))
    

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content', "page_type", 'cover_photo']
        widgets = {
            'content':CKEditor5Widget(config_name="default"),
            'cover_photo': forms.ClearableFileInput(attrs={
                'id': 'coverInput',
                'style': 'display:none;'
            }),
        }