from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from datetime import date

class CarModel(models.Model):
    name = models.CharField(max_length=100)
    is_concept = models.BooleanField(default=False)
    concept_year = models.IntegerField(
        null = True,
        blank = True,
        validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)]
    )
    brand = models.ForeignKey(
        'Brand',
        on_delete=models.CASCADE
    )
    engine = models.ForeignKey(
        'Engine',
        on_delete=models.CASCADE,
        null = True,
        blank = True
    )
    @property
    def year_from(self):
        if self.is_concept:
            return self.concept_year
        generation =  self.generations.order_by('year_from').first().year_from
        return generation if generation else None

    @property
    def year_to(self):
        generation = self.generations.order_by('-year_from').first().year_to
        return generation if generation else None

    def __str__(self):
        return self.name


class Generation(models.Model):
    car_model = models.ForeignKey(CarModel,on_delete=models.CASCADE,related_name='generations')
    name = models.CharField(max_length=100)
    year_from = models.IntegerField(validators=[MinValueValidator(1800)])
    year_to = models.IntegerField(
        null = True,
        blank = True,
        validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)],
    )
    still_produced = models.BooleanField(default=False)
    def clean(self):
        if self.year_to is not None and self.still_produced:
            raise ValidationError("Auto dalej produkowane")

        elif self.year_to is not None and self.year_from > self.year_to:
            raise ValidationError("Źle wpisane lata")

    def __str__(self):
        return f"{self.car_model} {self.name}"

class Engine(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)])
    powerHP = models.IntegerField(validators=[MaxValueValidator(99999)])
    brand = models.ForeignKey('Brand', on_delete=models.CASCADE)
    def __str__(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)])
    def __str__(self):
        return self.name
