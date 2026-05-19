from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Patient, Doctor, PatientDoctorMapping

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'password')
        # We make the password write_only so it never accidentally gets sent back in a response
        extra_kwargs = {'password': {'write_only': True}} 

    def create(self, validated_data):
        # This securely hashes the password before saving it to the database
        user = User.objects.create_user(**validated_data)
        return user

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__' # This tells Django to include every field (name, specialization)

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'
        # The user shouldn't type out who created the patient; the system should figure it out automatically.
        read_only_fields = ('created_by',) 

class MappingSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientDoctorMapping
        fields = '__all__'