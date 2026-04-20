from django.http import JsonResponse
from .models import Livro

# Create your views here.

def listar_livros(request):
    livros = Livro.objects.all().values()
    return JsonResponse(list(livros), safe=False)

def listar_por_status(request, status_url):
    livros = Livro.objects.filter(status=status_url).values()
    return JsonResponse(list(livros), safe=False)
