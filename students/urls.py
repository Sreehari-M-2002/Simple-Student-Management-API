from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_student),
    path('all/', views.get_students),
    path('<int:pk>/', views.get_student),
    path('update/<int:pk>/', views.update_student),
    path('delete/<int:pk>/', views.delete_student),
]