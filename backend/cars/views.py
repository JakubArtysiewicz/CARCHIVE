from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import CarModel
from .serialized import CarSerializer


@api_view(["GET"])
def cars(request):
    cars = CarModel.objects.all()

    brand = request.query_params.get("brand", None)
    engine = request.query_params.get("engine", None)

    if brand:
        cars = cars.filter(brand__name=brand)

    if engine:
        cars = cars.filter(engine__name=engine)

    serializer = CarSerializer(cars, many=True)

    return Response(serializer.data)

