from rest_framework import serializers
from .models import Inputs,relationship
class InputSerializer(serializers.ModelSerializer):
    class Meta:
        model=Inputs
        fields='__all__'
class relationshipSerializer(serializers.ModelSerializer):
    class Meta:
        model=relationship
        fields='__all__'