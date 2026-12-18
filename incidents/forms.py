
from django import forms
from .models import Complaint

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = [
            'consumer_name',
            'consumer_id',
            'email',
            'phone',
            'location',
            'category',
            'description',
        ]
