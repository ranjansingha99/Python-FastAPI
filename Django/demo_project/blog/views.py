from django.http import HttpResponse, JsonResponse
from .models import Article

# Create your views here.
# A View is a Python function that takes a Web Request and returns a Web Response.

def welcome_view(request):
    """
    A simple view returning raw HTML.
    Usually, you would use render(request, 'template.html') here 
    to return a full HTML page.
    """
    return HttpResponse("<h1>Welcome to the Django Blog!</h1><p>Check out /api/articles/ to see JSON data.</p>")

def article_list_api(request):
    """
    A basic API endpoint returning data from the database as JSON.
    For production APIs, you would use Django Rest Framework (DRF).
    """
    # Query all articles from the database using the ORM
    articles = Article.objects.all()
    
    # Convert the QuerySet into a list of dictionaries
    data = {"articles": list(articles.values("id", "title", "content", "created_at"))}
    
    # Return the JSON Response
    return JsonResponse(data)
