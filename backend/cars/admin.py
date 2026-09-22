from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django import forms

from .models import *

class CarModelAdminForm(forms.ModelForm):
    class Meta:
        model = CarModel
        fields = "__all__"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        if not self.instance.is_concept:
            self.fields["concept_year"].disabled = True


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