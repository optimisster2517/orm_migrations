from django.views.generic import ListView
from .models import Student


class StudentsView(ListView):
    model = Student
    template_name = 'school/students_list.html'
    context_object_name = 'students'
    
    def get_queryset(self):
        """
        Используем prefetch_related для оптимизации запросов.
        Вместо N+1 запросов (1 для студентов + N для каждого учителя)
        будет выполнено только 2 запроса:
        1. Получить всех студентов
        2. Получить всех связанных учителей одним запросом
        """
        return Student.objects.prefetch_related('teachers').all()
