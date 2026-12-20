from django.shortcuts import render
from rest_framework import generics
from rest_framework import permissions
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework import status
from mediaApp.models import *
from mediaApp.serializers import *

# Create your views here.
class uploadDocument(generics.CreateAPIView):
    queryset = Document.objects.all()
    serializer_class = DocumentSerializer
    permission_classes = [permissions.AllowAny]
    parser_classes = [MultiPartParser, FormParser]

# upload multiple files
class MultipleFileUploadAPIView(generics.GenericAPIView):
    serializer_class = MultipleFileUploadSerializer
    parser_classes = [MultiPartParser, FormParser]
    permission_classes = [permissions.AllowAny]

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        documents = serializer.save()
        return Response({
                'message': 'Files uploaded successfully',
                'total_files': len(documents),
                'files': [
                    {'id': document.id, 'title': document.title, 'file': document.file.url} 
                    for document in documents
                ]
            },status=status.HTTP_201_CREATED)