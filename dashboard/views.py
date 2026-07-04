from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from subscriptions.models import Subscription


class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        subscription = Subscription.objects.get(user=request.user)

        data = {
            "user": request.user.email,
            "plan": subscription.plan.name,
            "status": subscription.status,
            "storage_limit": subscription.plan.storage_limit,
            "max_projects": subscription.plan.max_projects,
            "subscription_end": subscription.end_date,
        }

        return Response(data)