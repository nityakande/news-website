from django.contrib import admin
from .models import Category, News

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at', 'is_featured')
    list_filter = ('category', 'created_at', 'is_featured')
    search_fields = ('title', 'content', 'author')
    date_hierarchy = 'created_at'
    list_editable = ('is_featured',)
