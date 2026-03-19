from django.db import models

class Pessoa(models.Model):
    nome = models.CharField(max_length=100)
    excluido = models.BooleanField(default=False)

    def __str__(self):
        return self.nome

class ContatoPessoa(models.Model):
    pessoa = models.ForeignKey(Pessoa, related_name='contatos', on_delete=models.CASCADE)
    numero_telefone = models.CharField(max_length=20)
    excluido = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.pessoa.nome} - {self.numero_telefone}"