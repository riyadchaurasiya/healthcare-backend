from rest_framework import viewsets, generics
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.contrib.auth.models import User
from .models import Patient, Doctor, PatientDoctorMapping
from .serializers import UserSerializer, PatientSerializer, DoctorSerializer, MappingSerializer

# 1. Registration View
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    # We allow anyone to access this view, otherwise new users couldn't sign up!
    permission_classes = (AllowAny,)
    serializer_class = UserSerializer

# 2. Doctor View
class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [IsAuthenticated]

# 3. Patient View
class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer
    permission_classes = [IsAuthenticated]

    # This ensures a logged-in user only sees the patients THEY created.
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)

    # When a patient is saved, this automatically attaches the currently logged-in user to the 'created_by' field.
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

# 4. Mapping View
class MappingViewSet(viewsets.ModelViewSet):
    queryset = PatientDoctorMapping.objects.all()
    serializer_class = MappingSerializer
    permission_classes = [IsAuthenticated]

    # This allows us to search for mappings by a specific patient ID if we want to.
    def get_queryset(self):
        queryset = super().get_queryset()
        patient_id = self.request.query_params.get('patient_id')
        if patient_id:
            queryset = queryset.filter(patient_id=patient_id)
        return queryset