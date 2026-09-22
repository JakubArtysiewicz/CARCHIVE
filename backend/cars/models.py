from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from datetime import date

class car_model(models.Model):
    name = models.CharField(max_length=100)
    is_concept = models.BooleanField(default=False)
    concept_year = models.IntegerField(
        null = True,
        blank = True,
        validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)]
    )
    brand = models.ForeignKey(
        'brand',
        on_delete=models.CASCADE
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


class generation(models.Model):
    car_model = models.ForeignKey(car_model,on_delete=models.CASCADE,related_name='generations')
    name = models.CharField(max_length=100)
    year_from = models.IntegerField(validators=[MinValueValidator(1800)])
    year_to = models.IntegerField(
        null = True,
        blank = True,
        validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)],
    )
    still_produced = models.BooleanField(default=False)
    def clean(self):
        if self.year_from > self.year_to:
            raise ValidationError("Źle wpisane lata")

        if self.year_to != None and self.still_produced:
            raise ValidationError("Auto dalej produkowane")

class engine(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)])
    powerHP = models.IntegerField(validators=[MaxValueValidator(99999)])
    brand = models.ForeignKey('brand', on_delete=models.CASCADE)

class brand(models.Model):
    name = models.CharField(max_length=100)
    year = models.IntegerField(validators=[MinValueValidator(1800), MaxValueValidator(date.today().year)])
