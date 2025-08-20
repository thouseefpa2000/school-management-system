from django.db import models
from django.contrib.auth.models import AbstractUser
# ----------------------------
# STUDENT MODEL
# ----------------------------
class studentsModel(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=10, unique=True)
    st_class = models.CharField(max_length=10)
    division = models.CharField(max_length=10)
    medium = models.CharField(max_length=10)
    photo = models.ImageField(null=True, blank=True, upload_to='photo/')

    def __str__(self):
        return f"{self.name} ({self.st_class}-{self.division})"


# ----------------------------
# TEACHER MODEL
# ----------------------------
class teacherModels(models.Model):
    name = models.CharField(max_length=100)
    salery = models.CharField(max_length=10)  # ⚠️ Spelling likely wrong: should be 'salary'
    subject = models.CharField(max_length=100)
    medium = models.CharField(max_length=10)
    photo = models.ImageField(null=True, blank=True, upload_to='photo/')


# ----------------------------
# SUBJECT MODEL
# ----------------------------
class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f"{self.name} ({self.code})"


# ----------------------------
# MARK MODEL
# ----------------------------
class Mark(models.Model):
    student = models.ForeignKey(studentsModel, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks_obtained = models.DecimalField(max_digits=5, decimal_places=2)
    max_marks = models.DecimalField(max_digits=5, decimal_places=2, default=100)

    def __str__(self):
        return f"{self.student.name} - {self.subject.name}: {self.marks_obtained}/{self.max_marks}"


class CustomUser(AbstractUser):
    USER_TYPE_CHOICES = (
        ('admin', 'Admin'),
        ('student', 'Student'),
        ('teacher', 'Teacher'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='student')
# class models 



from django.utils.text import slugify

class ClassModel(models.Model):
    classes = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)  # URL-safe field

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.classes)   # auto-generate slug from class name
        super().save(*args, **kwargs)

    def __str__(self):
        return self.classes



class VideoModel(models.Model):
    classes = models.ForeignKey(ClassModel, on_delete=models.CASCADE)
    subject = models.CharField(max_length=10)
    video = models.FileField(upload_to='videos/')  # saved in MEDIA/videos/

    def __str__(self):
        return f"{self.classes} - {self.subject}"

