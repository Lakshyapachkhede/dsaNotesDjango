from .models import Problem
from django.views.generic import ListView, DetailView



class ProblemListView(ListView):
    model = Problem
    context_object_name = 'problems'
    ordering = ['-date']

class ProblemDetailView(DetailView):
    model = Problem
    context_object_name = "problem"



