from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from django.db.models import Q
from django.conf import settings
import os
from .models import News, Category


def home(request):
    """View for the home page"""
    # Get featured news articles
    featured_news = News.objects.filter(is_featured=True).order_by('-created_at')[:5]
    
    # Get latest news articles
    latest_news = News.objects.order_by('-created_at')[:10]
    
    # Get all categories
    categories = Category.objects.all()
    
    context = {
        'featured_news': featured_news,
        'latest_news': latest_news,
        'categories': categories,
    }
    
    return render(request, 'news/home.html', context)


def article_detail(request, article_id):
    """View for the article detail page"""
    article = get_object_or_404(News, id=article_id)
    
    # Get related articles from the same category
    related_articles = News.objects.filter(category=article.category).exclude(id=article.id).order_by('-created_at')[:5]
    
    context = {
        'article': article,
        'related_articles': related_articles,
    }
    
    return render(request, 'news/article_detail.html', context)


def category_view(request, category_slug):
    """View for category-specific news"""
    category = get_object_or_404(Category, slug=category_slug)
    
    # Get all articles in this category
    articles_list = News.objects.filter(category=category).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(articles_list, 6)  # 6 articles per page
    page = request.GET.get('page')
    articles = paginator.get_page(page)
    
    # Get latest articles for sidebar
    latest_articles = News.objects.order_by('-created_at')[:5]
    
    context = {
        'category': category,
        'articles': articles,
        'latest_articles': latest_articles,
    }
    
    return render(request, 'news/category.html', context)


def search_view(request):
    """View for search results"""
    query = request.GET.get('q', '')
    
    if query:
        # Search in title, content, and author fields
        articles_list = News.objects.filter(
            Q(title__icontains=query) | 
            Q(content__icontains=query) | 
            Q(author__icontains=query)
        ).order_by('-created_at')
    else:
        articles_list = News.objects.none()
    
    # Pagination
    paginator = Paginator(articles_list, 6)  # 6 articles per page
    page = request.GET.get('page')
    articles = paginator.get_page(page)
    
    # Get latest articles for sidebar
    latest_articles = News.objects.order_by('-created_at')[:5]
    
    context = {
        'query': query,
        'articles': articles,
        'latest_articles': latest_articles,
    }
    
    return render(request, 'news/search_results.html', context)
