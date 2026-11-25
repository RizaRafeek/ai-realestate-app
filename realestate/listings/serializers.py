from rest_framework import serializers
from .models import Property, PropertyImage


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = '__all__'

    def validate_image(self, value):
        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError("File is too big. Maximum upload size is 5 MB")

        allowed_types = ['image/jpeg', 'image/png', 'image/webp']
        if value.content_type not in allowed_types:
            raise serializers.ValidationError("Only JPEG, PNG and WebP images are allowed")

        return value

class PropertySerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only = True)
    class Meta:
        model = Property
        fields = '__all__'
        read_only_fields = ('agent',)

    def validate_price_per_year(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price per year must be greater than zero")
        return value

    def validate_bedroom_count(self, value):
        if value < 0:
            raise serializers.ValidationError("Bedroom count cannot be negative")
        return value

    def validate_bathroom_count(self, value):
        if value is not None and value <=0:
            raise serializers.ValidationError("Bathroom count has to be positive or null")
        return value

    def validate_area_sqft(self, value):
        if value is not None and value <= 0:
            raise serializers.ValidationError("Area should be positive")
        return value