from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import *


@admin.register(CarModel)
class CarModelAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "year_from",
        "year_to",
        "is_concept",
        "concept_year",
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