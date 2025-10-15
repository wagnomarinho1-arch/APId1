from django.shortcuts import render
from rest_framework import viewsets
from tarefas import serializers
from tarefas import models

# Create your views here.

class TarefasViewSet(viewsets.ModelViewSet):
    serializer_class = serializers.TarefasSerializers
    queryset = models.Tarefa.objects.all()
