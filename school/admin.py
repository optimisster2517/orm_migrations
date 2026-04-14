from django.contrib import admin
from .models import Teacher, Student


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject']
    list_filter = ['subject']
    search_fields = ['name', 'subject']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'group', 'get_teachers']
    list_filter = ['group']
    search_fields = ['name']
    filter_horizontal = ['teachers']  # Удобный виджет для ManyToManyField

    def get_teachers(self, obj):
        """Отображает список учителей через запятую"""
        return ', '.join([teacher.name for teacher in obj.teachers.all()])
    
    get_teachers.short_description = 'Учителя'
