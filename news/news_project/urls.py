"""
URL configuration for news_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from news.api import LatestNewsAPIView, FeaturedNewsAPIView, CategoryNewsAPIView
from news import views

urlpatterns = [
    path('admin/', admin.site.urls),
    # Frontend views
    path('', views.home, name='home'),
    path('article/<int:article_id>/', views.article_detail, name='article_detail'),
    path('category/<slug:category_slug>/', views.category_view, name='category'),
    path('search/', views.search_view, name='search'),
    # API endpoints
    path('api/latest-news/', LatestNewsAPIView.as_view(), name='api-latest-news'),
    path('api/featured-news/', FeaturedNewsAPIView.as_view(), name='api-featured-news'),
    path('api/category/<slug:category_slug>/', CategoryNewsAPIView.as_view(), name='api-category-news'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
