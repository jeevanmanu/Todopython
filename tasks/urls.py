from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('edit/<int:id>/', views.edit_todo, name='edit'),

    path('delete/<int:id>/', views.delete_todo, name='delete'),

    path('complete/<int:id>/', views.complete_todo, name='complete'),

]