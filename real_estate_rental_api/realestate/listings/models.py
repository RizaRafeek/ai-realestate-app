from django.db import models
from django.db.models import Q
from django.contrib.auth.models import User


# Create your models here.
class Property(models.Model):

    class Meta:
        constraints = [
            models.CheckConstraint(
                check=Q(price_per_year__gt=0),
                name="property_price_per_year_gt_0",
             ),
            models.CheckConstraint(
                check=Q(area_sqft__gt=0) | Q(area_sqft__isnull=True),
                name="property_area_sqft_gt_0",
            ),
            models.CheckConstraint(
                check=Q(bathroom_count__gt=0) | Q(bathroom_count__isnull=True),
                name="property_bathroom_count_gt_0_or_null",
            ),
            models.CheckConstraint(
                check=Q(bedroom_count__gte=0),
                name="property_bedroom_count_gte_0",
            ),
        ]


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


class UserProfile(models.Model):
    class Role(models.TextChoices):
        AGENT = 'AGENT', 'Agent'
        TENANT = 'TENANT', 'Tenant'

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )
    role =  models.CharField(
        max_length=10,
        choices = Role.choices,
        default = Role.TENANT,
    )

    def __str__(self):
        return f"{self.user.username} - {self.role}"