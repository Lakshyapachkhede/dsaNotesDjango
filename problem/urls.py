from . import views
from django.urls import path


urlpatterns = [
    path('', views.ProblemListView.as_view(), name='problem-list'),
    path("problem/<int:pk>/", views.ProblemDetailView.as_view(), name="problem-detail"),

]


