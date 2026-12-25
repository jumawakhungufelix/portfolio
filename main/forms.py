from django import forms

class Contact(forms.Form):
    name = forms.CharField( max_length=20, required=False)
    email = forms.EmailField()
    subject = forms.CharField(max_length=200)
   
    
    