from .models import *
from rest_framework import serializers




class AtharSerializer(serializers.ModelSerializer):
    book = serializers.CharField(source='book.name')  
    person = serializers.CharField(source='person.name', allow_null =True)
    class Meta:
        model = Athar
        fields = ['num', 'athar', 'mainCategory', 'branchCategory', 'book', 'person']