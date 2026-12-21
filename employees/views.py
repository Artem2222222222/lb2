from rest_framework import viewsets

from .models import Department, Employee
from .serializers import DepartmentSerializer, EmployeeSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    """CRUD для сотрудников: list, retrieve, create, update, destroy."""

    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class DepartmentViewSet(viewsets.ModelViewSet):
    """CRUD для отделов."""

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
