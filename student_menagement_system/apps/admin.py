from django.contrib import admin
from django.contrib import admin
from .models import studentsModel, teacherModels, Mark, Subject, ClassModel, VideoModel

admin.site.register(ClassModel)
admin.site.register(VideoModel)

# Register your models here.
admin.site.register(studentsModel)
admin.site.register(teacherModels)
admin.site.register(Mark)
admin.site.register(Subject)