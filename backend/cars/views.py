from rest_framework import viewsets

from .models import CarModel
from .serialized import *


class CarViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = CarModel.objects.all()

    def get_serializer_class(self):
        if self.action == "list":
            return CarListSerializer

        return CarSerializer