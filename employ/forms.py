# working with django forms
from django import forms

class employinfo(forms.Form):
    name = forms.CharField(max_length= 100)
    address = forms.CharField(max_length=100)
    father_name = forms.CharField(max_length=100)
    mother_name = forms.CharField(max_length=100)
    gender = forms.CharField(max_length=10)
    email = forms.EmailField()
    salary = forms.IntegerField()
