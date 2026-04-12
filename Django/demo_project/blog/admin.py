from django.contrib import admin
from .models import Article

# Register your models here.
# By registering the Article model, Django will automatically generate
# a fully-functional CRUD interface for it in the /admin route.

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    # This dictates what columns to show in the list view of the admin panel.
    list_display = ('title', 'created_at')
    # Adds a search bar to search by title.
    search_fields = ('title',)
