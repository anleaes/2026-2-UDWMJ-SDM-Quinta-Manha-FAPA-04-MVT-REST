from django.urls import path
from . import views

app_name = 'exames'

urlpatterns = [
    path('adicionar/', views.add_exame, name = 'add_exame'),
    path('menu/', views.menu_exame, name = 'menu_exame'),
    path('lista/', views.list_exame,  name ='list_exame'),
    path('delete/<int:id_exame>/', views.delete_exame, name='delete_exame'),
    path('editar/<int:id_exame>/', views.edit_exame, name='edit_exame'),
    
]