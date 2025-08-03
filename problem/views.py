from .models import Problem
from django.views.generic import ListView, DetailView



class ProblemListView(ListView):
    model = Problem
    template_name = "problem/problem_list.html"
    context_object_name = 'problems'
    ordering = ['-date']
    paginate_by = 10

class ProblemDetailView(DetailView):
    model = Problem
    context_object_name = "problem"



