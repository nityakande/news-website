from rest_framework import generics
from .models import News, Category
from .serializers import NewsSerializer, CategorySerializer

class LatestNewsAPIView(generics.ListAPIView):
    serializer_class = NewsSerializer
    queryset = News.objects.all().order_by('-created_at')[:10]

class FeaturedNewsAPIView(generics.ListAPIView):
    serializer_class = NewsSerializer
    queryset = News.objects.filter(is_featured=True).order_by('-created_at')

class CategoryNewsAPIView(generics.ListAPIView):
    serializer_class = NewsSerializer
    
    def get_queryset(self):
        category_slug = self.kwargs.get('category_slug')
        return News.objects.filter(category__slug=category_slug).order_by('-created_at')