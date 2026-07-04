from django.shortcuts import render

# Create your views here.
from rest_framework import generics

from .models import Plan
from .serializers import PlanSerializer


class PlanListView(generics.ListAPIView):
    queryset = Plan.objects.filter(is_active=True)
    serializer_class = PlanSerializer