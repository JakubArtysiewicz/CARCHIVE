from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import CarModel
from .serialized import CarSerializer


@api_view(["GET"])
def cars(request):
    cars = CarModel.objects.all()
    serializer = CarSerializer(cars, many=True)

    return Response(serializer.data)