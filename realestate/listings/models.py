from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.CharField(max_length=500)
    property_type = models.CharField(max_length=50, choices=[('Apartment','Apartment'),('Villa','Villa'), ('Studio','Studio'), ('Townhouse', 'Townhouse'),('Penthouse','Penthouse'),('other','other')], default='other')
    price_per_year = models.DecimalField(max_digits=12, decimal_places=2)
    bedroom_count = models.IntegerField()
    bathroom_count= models.IntegerField(blank=True, null=True)
    area_sqft = models.IntegerField(blank=True, null=True)
    furnishing_status = models.CharField(max_length=50, choices=[('Furnished', 'Furnished'),('Not Furnished', 'Not Furnished'), ('Semi-Furnished', 'Semi-Furnished')], blank=True)
    location = models.CharField(max_length=100)
    agent = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.title + '--' + self.location


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='properties/')

    def __str__(self):
        return self.property.title