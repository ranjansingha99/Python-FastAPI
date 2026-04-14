# Phase 1: Django Fundamentals

Welcome to the foundation of Django. This tutorial covers the core mechanics of how Django organizes code, database schemas, and web requests.

## 1. Projects vs. Apps
Django has a specific vocabulary for code organization:
- **Project**: The entire web application. It contains the global settings and configurations. A project is a collection of apps.
- **App**: A modular, reusable piece of the web application that does exactly *one* thing (e.g., `blog`, `forum`, `users`). 

Think of the **Project** as the whole website and the **Apps** as the individual features.

## 2. The MVT Architecture
Django follows the **MVT (Model-View-Template)** architecture, which is an adaptation of the classic MVC (Model-View-Controller) pattern.

1. **Model (M)**: Represents the database schema and data logic (like MVC's Model).
2. **View (V)**: Receives the web request, retrieves data from the Model, and passes it to the Template (This acts like MVC's *Controller*).
3. **Template (T)**: Dictates the layout and presentation using HTML (like MVC's View).

**The Life of a Request:**
1. A user requests a URL (e.g., `yoursite.com/blog/`).
2. Django's `urls.py` looks at the URL and maps it to a specific **View**.
3. The **View** executes. It asks the **Model** for some data (e.g., "Give me the 5 latest blog posts").
4. The Model queries the database and gives the data back to the View.
5. The View passes that data to a **Template**.
6. The Template renders the final HTML and sends it back to the user's browser as an HTTP Response.

---

## 3. The ORM (Models)
The **Object-Relational Mapper (ORM)** is arguably Django's most powerful feature. It allows you to interact with your database using Python classes and methods instead of writing raw SQL strings (`SELECT * FROM ...`).

**Example: Defining a Model**
```python
# blog/models.py
from django.db import models

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
```
*When you run `python manage.py makemigrations` and `python manage.py migrate`, Django automatically turns this class into a SQL database table.*

**Example: Querying Data using the ORM**
```python
# Get all posts
all_posts = Post.objects.all()

# Get a specific post by ID
single_post = Post.objects.get(id=1)

# Filter posts
filtered_posts = Post.objects.filter(title__icontains="Django")
```

---

## 4. Views and Routing
A View is a Python function (or class) that takes a web request and returns a web response.

**Creating a View:**
```python
# blog/views.py
from django.shortcuts import render
from .models import Post

def post_list(request):
    posts = Post.objects.all() # Get all posts via ORM
    
    # Pass them to the template via a context dictionary
    context = {'posts': posts} 
    return render(request, 'blog/post_list.html', context)
```

**Routing the View:**
You need to tell Django which URL triggers this view.
```python
# blog/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('posts/', views.post_list, name='post_list'),
]
```

---

## 5. The Django Admin
Django automatically builds an incredible administrative interface based entirely on your Models.

To make a model visible in the Admin panel:
```python
# blog/admin.py
from django.contrib import admin
from .models import Post

admin.site.register(Post)
```
After creating a superuser (`python manage.py createsuperuser`), you can go to `/admin/` in your browser to add, edit, and delete `Post` records dynamically via a GUI out of the box!

---

### Interview Knowledge Check
*   **Prompt**: What is the difference between `manage.py` and `settings.py`?
    *   **Answer**: `settings.py` contains all the global configurations for your Django Project (databases, installed apps, middleware). `manage.py` is a command-line utility that lets you interact with your project (run server, run migrations, run tests).
*   **Prompt**: Explain the N+1 query problem, how do you fix it in Django?
    *   **Answer**: N+1 occurs when you fetch a list of items (1 query), and then in a loop, you fetch a related object for each item (N queries), crushing database performance. In Django, we solve this using `select_related()` (for foreign keys) and `prefetch_related()` (for many-to-many fields) which fetch the related data concurrently in advance.
