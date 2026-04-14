# Phase 3: Advanced Core Concepts

At this point, you know how to query data, send it to a template, and capture user submissions safely via Forms. Now it's time to dive into the core backend mechanisms that make Django so resilient.

## 1. Custom User Models
Out of the box, Django provides a robust authentication system (login, logout, password hashing, permissions). However, a standard requirement in web dev is capturing more info on a user beyond `username` and `email` (e.g., `phone_number`, `bio`).

**The Golden Rule**: *ALWAYS* set up a Custom User Model at the very start of a Django project, BEFORE your first database migration.

```python
# users/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    # AbstractUser gives us username, email, password, etc.
    # We just add what we need.
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.username
```

In `settings.py`, you instruct Django to use this instead of the built-in user:
```python
AUTH_USER_MODEL = 'users.CustomUser'
```

---

## 2. Middleware
Middleware is a framework of hooks into Django's request/response processing. It’s a light, low-level "plugin" system for globally altering Django’s input or output.

**How it works**:
Every request that hits Django passes through a layer of Middlewares *from top to bottom* before hitting your View, and every response passes through them *from bottom to top* on the way back to the user.

**Use Cases**:
- **AuthenticationMiddleware**: Looks at the session cookie and attaches `request.user` to every request.
- **SecurityMiddleware**: Enforces HTTPS/HSTS on connections.
- **Custom Logger**: Recording every endpoint hit.

**Creating Custom Middleware**:
```python
# Create a file middleware.py in your app
import time

class SimpleLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Code executed BEFORE the view is called
        start_time = time.time()

        response = self.get_response(request) # This passes the request to the next middleware or View

        # Code executed AFTER the view returns the response
        process_time = time.time() - start_time
        print(f"[{request.method}] {request.path} took {process_time:.4f}s")

        return response
```
You then add `"myapp.middleware.SimpleLoggingMiddleware"` to the `MIDDLEWARE` array in `settings.py`.

---

## 3. Django Signals
Django includes a "signal dispatcher" which helps decoupled applications get notified when actions occur elsewhere in the framework. Essentially, it is a Publish-Subscribe (Pub/Sub) pattern internally.

**Use Case**: You want to automatically perform an action (like sending a Welcome Email or creating a UserProfile) every time a new User object is saved to the DB, but you don't want to clutter the `CustomUser` model's `save()` method.

```python
# users/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import CustomUser

# This decorator tells the function to 'listen' for the post_save event of CustomUser
@receiver(post_save, sender=CustomUser)
def send_welcome_email(sender, instance, created, **kwargs):
    if created:
        print(f"Sending welcome email to new user {instance.email}!")
```

*Note: Signals can be tough to debug because execution becomes implicit rather than explicit. Overuse is considered an anti-pattern. Use them sparingly, mainly for decoupling distinct apps.*

---

### Interview Knowledge Check
*   **Prompt**: What is Middleware in Django? Give two examples of built-in middleware.
    *   **Answer**: Middleware are python classes that hook into Django's request/response lifecycle. They can process data globally before it reaches a View, or alter the outgoing Response. `AuthenticationMiddleware` attaches the logged-in user to the incoming `request.user` object. `CsrfViewMiddleware` rejects incoming POST requests that lack a valid CSRF token.
*   **Prompt**: Explain what Django Signals are and when you would use them.
    *   **Answer**: Django signals are an implementation of the observer design pattern, allowing decoupled applications to get notified when certain events occur (like saving a model row). I would use `post_save` or `pre_delete` signals to trigger side-effects like sending transactional emails or creating corresponding user profile rows, ensuring the core `User` model's logic remains isolated.
