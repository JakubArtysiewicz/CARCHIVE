from rest_framework import serializers
from .models import CarModel
from .models import Generation

class GenerationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Generation
        fields = (
            "id",
            "name",
            "year_from",
            "year_to",
        )

class CarSerializer(serializers.ModelSerializer):
    year_from = serializers.ReadOnlyField()
    year_to = serializers.ReadOnlyField()
    generations = GenerationSerializer(many=True, read_only=True)

    class Meta:
        model = CarModel
        fields = [
            "id",
            "name",
            "is_concept",
            "concept_year",
            "year_from",
            "year_to",
            "engine",
            "generations"
        ]
class CarListSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarModel
        fields = [
            "id",
            "name",
            "is_concept",
            "year_from",
            "year_to",
        ]