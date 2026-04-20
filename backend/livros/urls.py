from django.urls import path
from .views import listar_livros, listar_por_status

urlpatterns = [
    path('livros', listar_livros),
    path('livros/status/<str:status_url>/', listar_por_status),
]

