# pessoas/views.py
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Pessoa, ContatoPessoa
from .serializers import PessoaSerializer, ContatoPessoaSerializer
from rest_framework.permissions import IsAuthenticated

class PessoaViewSet(viewsets.ModelViewSet):
    queryset = Pessoa.objects.filter(excluido=False)
    serializer_class = PessoaSerializer
    permission_classes = [IsAuthenticated]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.excluido = True
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)

    @action(detail=False, methods=['get'])
    def listar_com_contatos(self, request):
        pessoas = Pessoa.objects.filter(excluido=False)
        serializer = PessoaSerializer(pessoas, many=True)
        return Response(serializer.data)

class ContatoPessoaViewSet(viewsets.ModelViewSet):
    queryset = ContatoPessoa.objects.filter(excluido=False)
    serializer_class = ContatoPessoaSerializer
    permission_classes = [IsAuthenticated]

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.excluido = True
        instance.save()
        return Response(status=status.HTTP_204_NO_CONTENT)
