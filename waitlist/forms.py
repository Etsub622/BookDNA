from django import forms

class BetaApplicationForm(forms.Form):
    email = forms.EmailField(
        label='Email address',
        widget=forms.EmailInput(attrs={
            'class': 'form-control', 
            'placeholder': 'email address',
        })
    )

