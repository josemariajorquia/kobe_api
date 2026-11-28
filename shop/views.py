from rest_framework import viewsets, filters
from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "colorway", "description"]
    ordering_fields = ["price", "name", "release_year", "stock"]

    def get_queryset(self):
        qs = Product.objects.all()
        model = self.request.query_params.get("model")
        if model:
            qs = qs.filter(model__iexact=model)
        return qs