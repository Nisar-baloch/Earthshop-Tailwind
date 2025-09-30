from django import forms
from django.core.validators import RegexValidator
from .models import Customer

# Optional phone number validator
phone_validator = RegexValidator(
    regex=r'^\+?\d{7,15}$',
    message='Enter a valid phone number (7–15 digits, optional +).'
)

class CustomerForm(forms.ModelForm):
    alternate_mobile = forms.CharField(
        required=False,
        validators=[phone_validator],
        widget=forms.TextInput(
            attrs={
                'class': 'input input-md input-bordered w-full',
                'placeholder': 'Alternate mobile number'
            }
        )
    )

    class Meta:
        model = Customer
        fields = [
            'name',
            'father_name',
            'city',
            'cnic',
            'alternate_mobile',
            'resident',
            'address',
        ]
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'input input-md input-bordered w-full',
                'placeholder': 'Customer name'
            }),
            'father_name': forms.TextInput(attrs={
                'class': 'input input-md input-bordered w-full',
                'placeholder': 'Father name'
            }),
            'city': forms.TextInput(attrs={
                'class': 'input input-md input-bordered w-full',
                'placeholder': 'City'
            }),
            'cnic': forms.TextInput(attrs={
                'class': 'input input-md input-bordered w-full',
                'placeholder': 'cnic'
            }),
            'resident': forms.TextInput(attrs={
                'class': 'input input-md input-bordered w-full',
                'placeholder': 'Resident (Owner/Tenant)'
            }),
            'address': forms.Textarea(attrs={
                'class': 'textarea textarea-bordered w-full h-28',
                'placeholder': 'Complete address'
            }),
        }
