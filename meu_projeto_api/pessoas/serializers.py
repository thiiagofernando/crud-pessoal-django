from rest_framework import serializers
from .models import Pessoa, ContatoPessoa

class ContatoPessoaSerializer(serializers.ModelSerializer):

    pessoa_id = serializers.PrimaryKeyRelatedField(
        queryset=Pessoa.objects.all(), source='pessoa', write_only=False
    )

    class Meta:
        model = ContatoPessoa
        fields = ['id','pessoa_id', 'numero_telefone', 'excluido']
        read_only_fields =  ['id','excluido']

class PessoaSerializer(serializers.ModelSerializer):
    contatos = ContatoPessoaSerializer(many=True, read_only=True) 

    class Meta:
        model = Pessoa
        fields = ['id', 'nome', 'excluido', 'contatos']
        read_only_fields = ['id','excluido']