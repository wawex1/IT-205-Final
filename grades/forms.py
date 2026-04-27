from django import forms
from .models import GradeRecord

class GradeRecordForm(forms.ModelForm):
    class Meta:
        model = GradeRecord
        fields = ['student', 'subject', 'grade', 'status']