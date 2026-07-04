from rest_framework import serializers

from .models import Subscription


class SubscriptionSerializer(serializers.ModelSerializer):
    plan = serializers.StringRelatedField()

    class Meta:
        model = Subscription
        fields = "__all__"
        read_only_fields = (
            "user",
            "status",
            "start_date",
        )