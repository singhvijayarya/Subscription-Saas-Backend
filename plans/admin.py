from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Plan


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "monthly_price",
        "yearly_price",
        "storage_limit",
        "max_projects",
        "is_active",
    )