from django import forms
from django.contrib.auth.models import User
from .models import ProfilSiswa

class RegisterForm(forms.ModelForm):
    username = forms.CharField(label="Username")
    password = forms.CharField(label="Password", widget=forms.PasswordInput)
    confirm_password = forms.CharField(label="Konfirmasi Password", widget=forms.PasswordInput)

    class Meta:
        model = ProfilSiswa
        fields = ['nama_siswa', 'nama_ortu']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm = cleaned_data.get("confirm_password")
        if password != confirm:
            raise forms.ValidationError("Password tidak cocok")
        return cleaned_data
