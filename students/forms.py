from django import forms
from .models import Student

class StudentForm(forms.ModelForm):

    class Meta:
        model = Student

        fields = [
            'roll_number',
            'name',
            'student_class',
            'section',
            'age',
            'gender',
            'phone',
            'email'
        ]