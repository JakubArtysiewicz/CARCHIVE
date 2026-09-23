from rest_framework import serializers
from .models import CarModel

class CarSerializer(serializers.ModelSerializer):
    year_from = serializers.ReadOnlyField()
    year_to = serializers.ReadOnlyField()

    class Meta:
        model = CarModel
        fields = [
            "id",
            "name",
            "is_concept",
            "concept_year",
            "year_from",
            "year_to",
            "engine"
        ]