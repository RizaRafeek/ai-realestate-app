from django_filters import FilterSet, NumberFilter
from .models import Property

class PropertyFilter(FilterSet):
    min_price = NumberFilter(
        field_name = 'price_per_year',
        lookup_expr='gte'
    )
    max_price = NumberFilter(
        field_name = 'price_per_year',
        lookup_expr = 'lte'
    )
    class Meta:
        model = Property
        fields =['property_type']


