from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register('listings', views.PropertyViewset, basename='Property')
router.register('images', views.PropertyImageViewSet, basename='PropertyImage')

urlpatterns = [
    path('', include(router.urls)),
]