from django.shortcuts import render

from .models import FormData
from .serializers import FormDataSerializer
from rest_framework import generics

class FormDataListCreate(generics.ListCreateAPIView):
    queryset = FormData.objects.all()
    serializer_class =  FormDataSerializer
     
class FormDataDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = FormData.objects.all()
    serializer_class = FormDataSerializer
    lookup_field = 'id'
    
    