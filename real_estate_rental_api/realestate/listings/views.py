from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.exceptions import PermissionDenied, NotFound
from .serializers import PropertySerializer, PropertyImageSerializer, UserRegistrationSerializer
from .models import Property, PropertyImage
from .permissions import UserPermissions, PropertyImagePermissions
from .filters import PropertyFilter
from .pagination import PropertyPagination
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny




# Create your views here.
class PropertyViewset(viewsets.ModelViewSet):
    serializer_class = PropertySerializer
    queryset = Property.objects.prefetch_related('images').order_by('id')

    permission_classes = [UserPermissions]

    pagination_class = PropertyPagination

    filterset_class = PropertyFilter

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    search_fields = ['title', 'description', 'location']

    ordering_fields = ['price_per_year', 'area_sqft', 'bedroom_count']

    
    def perform_create(self, my_serializer):
        my_serializer.save(agent = self.request.user)



class PropertyImageViewSet(viewsets.ModelViewSet):
    serializer_class = PropertyImageSerializer
    queryset = PropertyImage.objects.all().order_by('id')

    permission_classes = [PropertyImagePermissions]


    def perform_create(self, serializer):
        property_id = self.request.data.get('property')
        
        try:
            property = Property.objects.get(id=property_id)
        except Property.DoesNotExist:
            raise NotFound("Property not found.")

        if property.agent != self.request.user:
            raise PermissionDenied("You can only upload images for your own properties")

        serializer.save()


class UserRegistrationView(CreateAPIView):
    serializer_class = UserRegistrationSerializer
    permission_classes = [AllowAny]

    


    
    
