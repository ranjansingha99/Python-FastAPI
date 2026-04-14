# Phase 4: Building APIs (Django Rest Framework)

In modern web architecture, Django often operates strictly as a backend server that talks to a frontend Single Page Application (React/Vue/Angular) or a Mobile App via JSON APIs.

To convert Django's HTTP-rendered HTML approach into a REST JSON API approach, we install a third-party library: **Django Rest Framework (DRF)**.

## 1. Serializers vs. Forms
In MVT, you used `Forms/ModelForms` to accept user input (Strings/HTML) and turn them into querysets/database rows. 

In APIs, you receive JSON and must send JSON. A **Serializer** bridges the gap. It transforms complex data types (like Django QuerySets and Models) into JSON data, a process known as serialization (and vice versa for deserialization).

**Example: ModelSerializer**
```python
# blog/serializers.py
from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'created_at']
```
*Notice how identical this syntax is to Django's `ModelForm` from Phase 2.*

## 2. API Views
Just as Django has Class-Based Views (CBVs), DRF supplies API-specific Views that handle JSON response mapping, Authentication layers, and parsing.

```python
# blog/api_views.py
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Post
from .serializers import PostSerializer

@api_view(['GET'])
def get_posts_api(request):
    posts = Post.objects.all()
    # many=True because we are serializing a List of objects, not just one.
    serializer = PostSerializer(posts, many=True) 
    return Response(serializer.data) # Response() automatically turns the dict into proper JSON and sets headers!
```

## 3. ViewSets and Routers
A **ViewSet** combines the logic for an entire set of related endpoints (`GET list`, `GET retrieve`, `POST create`, `PUT update`, `DELETE destroy`) into a single class.

```python
# blog/api_views.py
from rest_framework import viewsets
from .models import Post
from .serializers import PostSerializer

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
```

You then use a **Router** instead of `urls.py` `path()` definitions:
```python
# blog/urls.py
from rest_framework.routers import DefaultRouter
from .api_views import PostViewSet

router = DefaultRouter()
# Automatically generates /posts/ (GET, POST) and /posts/<id>/ (GET, PUT, DELETE)
router.register(r'api/posts', PostViewSet, basename='post')

urlpatterns = router.urls
```

## 4. API Authentication (Token/JWT)
Web browsers handle sessions and cookies automatically. Mobile apps and React apps do not. Therefore, APIs rely on Token Authentication.

1. User sends `{ "username": "admin", "password": "123" }` to an endpoint.
2. Django validates credentials and returns a Token: `{"token": "abcdef123y45"}`.
3. The React app saves this token to LocalStorage.
4. For all future secure requests, React includes this string in the HTTP Header: `Authorization: Token abcdef123y45`
5. DRF reads the header, cross-references it, and sets `request.user` automatically!

Most modern systems bypass standard Tokens and use **JSON Web Tokens (JWT)** via the `djangorestframework-simplejwt` package, which involves stateless short-lived Access Tokens and long-lived Refresh Tokens.

---

### Interview Knowledge Check
*   **Prompt**: What is the purpose of a Serializer in Django Rest Framework?
    *   **Answer**: A Serializer is fundamentally responsible for converting complex Django data types, like Model instances and QuerySets, into native Python data types that can be easily rendered into JSON/XML, to be consumed by client applications. Conversely, it provides deserialization, parsing incoming JSON, validating the data against model constraints, and creating/updating database rows via the ORM.
*   **Prompt**: Explain the difference between DRF APIView and ModelViewSet.
    *   **Answer**: `APIView` provides maximum flexibility, requiring you to manually write the logical handler for each HTTP method (def get, def post). `ModelViewSet`, built on top of generic mixins, abstracts away all CRUD functionality; by merely supplying a `queryset` and `serializer_class`, DRF automatically generates the list, retrieve, create, update, and destroy actions along with auto-routing capabilities.
