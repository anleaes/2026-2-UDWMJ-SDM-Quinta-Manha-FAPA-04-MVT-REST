from django.urls import path
from . import views

app_name = 'agendamentos'

urlpatterns = [
    path('menu/', views.menu_agendamento, name = 'menu_agendamento'),
    path('adicionar/', views.add_agendamento, name = 'add_agendamento'),
    path('lista/', views.list_agendamento,  name ='list_agendamento'),
    path('deletar/<int:id_agendamento>/', views.delete_agendamento, name='delete_agendamento'),
    path('editar/<int:id_agendamento>/', views.edit_agendamento, name = 'edit_agendamento'),
    
]