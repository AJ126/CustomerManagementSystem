from rest_framework import serializers
from mediaApp.models import *
import os

class DocumentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Document
        fields ='__all__'

    # add validation to check file size
    def validate_file(self, value):
        max_size = 5 * 1024 * 1024
        if value.size > max_size:
            raise serializers.ValidationError('File size must not exceed 5 MB.')
        return value

    # validation for file extention
    def validate_file(self, value):
        allowed_extensions = ['.pdf', '.docx', '.txt']
        extension = os.path.splitext(value.name)[1].lower()
        if extension not in allowed_extensions:
            raise serializers.ValidationError('Only PDF, DOCX and TXT files are allowed.')
        return value

class CustomerProfilePicSerializer(serializers.ModelSerializer):
    class Meta:
        models = CustomerProfilePicture
        fields = '__all__'

# multi file upload serializer
class MultipleFileUploadSerializer(serializers.Serializer):
    files = serializers.ListField(child=serializers.FileField(), allow_empty=False)
    def create(self, validated_data):
        customer = validated_data['customer']
        files = validated_data['files']
        documents = []
        for file in files:
            document = Document.objects.create(title=file.name, file=file)
            documents.append(document)
        return documents