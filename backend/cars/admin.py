from django import forms
from django.contrib import admin
from .models import *


@admin.register(CarModel)
class CarModelAdmin(admin.ModelAdmin):

    formfield_overrides = {
        models.IntegerField: {
            "widget": forms.NumberInput(attrs={"min": 1800})
        }
    }

    list_display = (
        "name",
        "year_from",
        "year_to",
        "is_concept",
        "concept_year",
        "engine"
    )

    list_filter = (
        "is_concept",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )

    class Media:
        js = ("cars/js/car_model_admin.js",)

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = (
        "name",
    )
    search_fields = (
        "name",
    )
    ordering = (
        "name",
    )
    list_filter = (
        "name",
    )

admin.site.register(Generation)
admin.site.register(Engine)