from django.db import models
from django.utils import timezone

# Create your models here.
class CakesVarity(models.Model):
    CAKES_TYPE_CHOICE = [
        ('BL', 'BLACK FOREST'),
        ('RV', 'RED VELVET'),
        ('CT', 'CHOCOLATE TRUFFLE'),
        ('PL', 'PINEAPPLE CAKE'),
        ('VR', 'VANILLA RASPBERRY'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="cakes/")
    date_added = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=2, choices=CAKES_TYPE_CHOICE)