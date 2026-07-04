from django.urls import path

from .views import (
    SubscribeView,
    CurrentSubscriptionView,
    CancelSubscriptionView,
    UpgradeSubscriptionView,
)

urlpatterns = [
    path("subscribe/", SubscribeView.as_view()),
    path("current/", CurrentSubscriptionView.as_view()),
    path("cancel/", CancelSubscriptionView.as_view()),
    path("upgrade/", UpgradeSubscriptionView.as_view()),
]