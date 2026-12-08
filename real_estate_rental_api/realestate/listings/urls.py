from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .views import UserRegistrationView


router = DefaultRouter()
router.register('listings', views.PropertyViewset, basename='Property')
router.register('images', views.PropertyImageViewSet, basename='PropertyImage')

urlpatterns = [
    path('register/', UserRegistrationView.as_view(), name='user-register'),
    path('', include(router.urls)),
]