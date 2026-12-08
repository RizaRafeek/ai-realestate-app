from rest_framework import serializers
from .models import Property, PropertyImage, UserProfile
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction

class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['id','image', 'property']
        read_only_fields = ('id',)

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
        fields = ['id','title', 'description', 'property_type', 'price_per_year','bedroom_count', 'bathroom_count', 'area_sqft', 'furnishing_status', 'location', 'agent', 'images']
        read_only_fields = ('agent','id')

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


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    password2 = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2']

    def validate_email(self, value):
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "A user with this email address already exists."
            )

        return value
    

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError(
                {'password': 'Password do not match'}
            )
        user = User(
            username=attrs.get('username'),
            email=attrs.get('email')
        )

        try:
            validate_password(attrs['password'], user=user)
        except DjangoValidationError as e:
            raise serializers.ValidationError({
                'password': e.messages
            })
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        validated_data.pop('password2')

        user = User.objects.create_user(**validated_data)

        UserProfile.objects.create(
            user=user,
            role=UserProfile.Role.TENANT
        )
        return user
    