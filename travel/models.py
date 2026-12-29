from django.db import models


class Destination(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    tag = models.CharField(max_length=100)
    price = models.CharField(max_length=20)
    nights = models.CharField(max_length=20)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    image = models.URLField()

    def __str__(self):
        return f"{self.name}, {self.country}"


class Booking(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    destination = models.CharField(max_length=120)
    date = models.CharField(max_length=30, blank=True)
    travelers = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.destination}"
