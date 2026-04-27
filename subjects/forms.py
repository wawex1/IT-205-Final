from django import forms
from .models import Subject
from students.models import Student
from grades.models import GradeRecord

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'code', 'description', 'credits', 'department']

class EnrollStudentForm(forms.ModelForm):
    student = forms.ModelChoiceField(
        queryset=Student.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = GradeRecord
        fields = ['student']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
        }