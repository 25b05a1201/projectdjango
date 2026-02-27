from django import forms 
from .models import Student
class signupform(forms.Form):
    class Meta:
        model = Student
        fields = ['username', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput()
        }

class EmailForm(forms.Form):
    subject = forms.CharField(max_length=100)
    message = forms.CharField(widget=forms.Textarea)
    sender = forms.EmailField()
