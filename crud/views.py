from django.shortcuts import render
from .models import Inputs,relationship
from django.http import HttpResponse
from rest_framework.viewsets import GenericViewSet
from .serializers import InputSerializer,relationshipSerializer
from rest_framework import viewsets,mixins
# from rest_framework import generics
# from rest_framework import viewsets
# from rest_framework.response import Response
# from rest_framework.decorators import api_view
# from rest_framework.views import APIView
# from rest_framework import mixins
# from rest_framework import generics.GenericAPIView
# from rest_framework import generics.viewsets
# from rest_framework import generics.viewsets.GenericViewSet
# from rest_framework import generics.viewsets.ModelViewSet

# Create your views here.
class InputViewSet(mixins.ListModelMixin,mixins.CreateModelMixin,mixins.UpdateModelMixin,mixins.DestroyModelMixin,viewsets.GenericViewSet):
    queryset=Inputs.objects.all()
    serializer_class=InputSerializer
class relationshipViewSet(mixins.ListModelMixin,mixins.CreateModelMixin,viewsets.GenericViewSet):
    queryset=relationship.objects.all()
    serializer_class=relationshipSerializer
