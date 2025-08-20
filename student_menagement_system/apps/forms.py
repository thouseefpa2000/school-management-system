from django import forms
from . models import studentsModel, teacherModels, Mark, Subject,VideoModel

# ---------------------------
# STUDENT FORM
# ---------------------------
class studentForm(forms.ModelForm):
    class Meta:
        model = studentsModel
        fields = ['name', 'roll_no', 'st_class', 'division', 'medium', 'photo']  

# ---------------------------
# TEACHER FORM
# ---------------------------
from django import forms
from .models import teacherModels

class teacherForm(forms.ModelForm):
    class Meta:
        model = teacherModels
        fields = ['name', 'subject', 'salery', 'medium', 'photo']  # keep 'salery' unless DB column renamed

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter teacher name'
            }),
            'subject': forms.TextInput(attrs={
                'placeholder': 'Enter subject'
            }),
            'salery': forms.NumberInput(attrs={
                'placeholder': 'Enter salary'
            }),
            'medium': forms.TextInput(attrs={
                'placeholder': 'Enter medium'
            }),
            'photo': forms.ClearableFileInput(),
        }

# ---------------------------
# MARK FORM
# ---------------------------
class markForm(forms.ModelForm):
    class Meta:
        model = Mark
        fields = ['student', 'subject', 'marks_obtained', 'max_marks']  

# ---------------------------
# SUBJECT FORM
# ---------------------------
class subjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ['name', 'code']

# forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class StudentRegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'student'
        if commit:
            user.save()
        return user

class TeacherRegisterForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'teacher'
        if commit:
            user.save()
        return user

class VideoForm(forms.ModelForm):
    class Meta:
        model=VideoModel
        fields=['classes','video','subject']