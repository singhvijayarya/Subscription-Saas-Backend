from django.shortcuts import render

# Create your views here.
from datetime import timedelta

from django.utils import timezone

from rest_framework import generics, status
from rest_framework.response import Response

from plans.models import Plan

from .models import Subscription
from .serializers import SubscriptionSerializer


class SubscribeView(generics.CreateAPIView):
    serializer_class = SubscriptionSerializer

    def post(self, request):

        plan_id = request.data.get("plan_id")

        plan = Plan.objects.get(id=plan_id)

        subscription, created = Subscription.objects.update_or_create(
            user=request.user,
            defaults={
                "plan": plan,
                "status": "ACTIVE",
                "start_date": timezone.now(),
                "end_date": timezone.now() + timedelta(days=30),
            },
        )

        return Response(
            SubscriptionSerializer(subscription).data,
            status=status.HTTP_200_OK,
        )


class CurrentSubscriptionView(generics.RetrieveAPIView):
    serializer_class = SubscriptionSerializer

    def get_object(self):
        return Subscription.objects.get(user=self.request.user)
class CancelSubscriptionView(generics.UpdateAPIView):
    serializer_class = SubscriptionSerializer

    def update(self, request, *args, **kwargs):
        subscription = Subscription.objects.get(user=request.user)

        subscription.status = "CANCELLED"
        subscription.save()

        return Response(SubscriptionSerializer(subscription).data)
    
class UpgradeSubscriptionView(generics.UpdateAPIView):
    serializer_class = SubscriptionSerializer

    def update(self, request, *args, **kwargs):

        plan_id = request.data.get("plan_id")

        plan = Plan.objects.get(id=plan_id)

        subscription = Subscription.objects.get(user=request.user)

        subscription.plan = plan
        subscription.save()

        return Response(SubscriptionSerializer(subscription).data)