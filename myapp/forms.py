from django import forms
from myapp.models import *
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    
    def __init__(self,*args,**kwargs):
        super(RegistrationForm, self).__init__(*args, **kwargs)
        
    username = forms.CharField(widget=forms.TextInput(attrs={"placeholder":"username","class":"form-control"}))   
    email = forms.EmailField(widget=forms.EmailInput(attrs={"placeholder":"email","class":"form-control"}))    
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"password1","class":"form-control"})) 
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={"placeholder":"password2","class":"form-control"})) 
        
    class Meta:
        model = Myuser
        fields = ['username','email','password1','password2']



class StudentsForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = ['first_name', 'last_name', 'phone_number', 'gender', 'department', 'faculty', 'institution']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'gender': forms.Select(attrs={'class': 'form-control'}),
            'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Department'}),
            'faculty': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Faculty'}),
            'institution': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Institution'}),
        }
   

class PaymentForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
    phone = forms.CharField(max_length=20, required=False)
    amount = forms.DecimalField(
    max_digits=10,
    decimal_places=2,
    widget=forms.NumberInput(attrs={'class': 'form-control', 'readonly': 'readonly'})
)
 
 
 
