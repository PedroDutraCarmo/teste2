from django.db import models

# Create your models here.

class Livro(models.Model):
    STATUS_LEITURA = [
        ('QUERO_LER', 'Quero ler'),
        ('LENDO', 'Lendo'),
        ('CONCLUIDO', 'Concluído'),
    ]

    titulo = models.CharField(max_length=255)
    autor = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_LEITURA, default='QUERO_LER')
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.titulo