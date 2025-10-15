from django.contrib.auth.models import Group, User
from rest_framework import serializers
from tarefas import models

class TarefasSerializers(serializers.ModelSerializer):
    class Meta:
        model = models.Tarefa
        fields = "__all__"

