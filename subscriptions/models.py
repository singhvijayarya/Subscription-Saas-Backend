from django.db import models
from django.conf import settings
from plans.models import Plan


class Subscription(models.Model):
    STATUS_CHOICES = (
        ("ACTIVE", "Active"),
        ("CANCELLED", "Cancelled"),
        ("EXPIRED", "Expired"),
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="subscription",
    )

    plan = models.ForeignKey(
        Plan,
        on_delete=models.CASCADE,
        related_name="subscriptions",
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="ACTIVE",
    )

    start_date = models.DateTimeField(auto_now_add=True)

    end_date = models.DateTimeField()

    auto_renew = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.email} - {self.plan.name}"