# Phase 2: User Interfaces and Forms

Now that we know how data goes from the Database (Models) to the Python logical layer (Views), we need to display it to the user. This phase covers Django's Templating Language and Forms functionality.

## 1. Django Templating Language (DTL)
Django uses its own templating engine to generate dynamic HTML.
In your View, when you call `render(request, 'template.html', {'variable': value})`, that dictionary is called the **Context**. The template can read this context.

### Variables and Tags
Wait, this isn't just HTML! Django injects syntax for logic:
- **`{{ variable }}`**: Outputs the value of a variable.
- **`{% tag %}`**: Executes logical tags (like loops, ifs, block inheritance).

```html
<!-- Example of DTL -->
<h1>Blog Posts</h1>

{% if posts %}
    <ul>
    {% for post in posts %}
        <li>{{ post.title }} - Created on {{ post.created_at|date:"M d, Y" }}</li>
    {% endfor %}
    </ul>
{% else %}
    <p>No posts available.</p>
{% endif %}
```
*Note the pipeline `|date:"M d, Y"` - this is a Template Filter, used to alter the given variable's appearance.*

### Template Inheritance
Instead of copying and pasting the header and footer onto every page (`index.html`, `about.html`), you create a `base.html` that contains structural blocks.

**`base.html`:**
```html
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}My Site{% endblock %}</title>
</head>
<body>
    <nav>Navigation Bar Here</nav>
    
    <main>
        {% block content %}
        <!-- Child templates will inject their HTML here -->
        {% endblock %}
    </main>
</body>
</html>
```

**`home.html` (Child Template):**
```html
{% extends 'base.html' %}

{% block title %}Home Page{% endblock %}

{% block content %}
    <h1>Welcome Home</h1>
    <p>This paragraph is injected seamlessly into base.html</p>
{% endblock %}
```

---

## 2. Django Forms
Handling HTML `<form>` inputs manually is tedious and insecure. You must catch POST requests, validate strings, map them to columns, and guard against exploits. Django simplifies all of this through **Forms**.

### Standard Forms vs. ModelForms
- **Standard Forms**: Good for arbitrary data (e.g., Contact Us emails).
- **ModelForms**: Good for creating/editing Database models. (90% of the time, you use ModelForms).

**Creating a ModelForm:**
```python
# blog/forms.py
from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content'] # The fields we want the user to fill out
```

**Using the Form in a View:**
```python
# blog/views.py
from django.shortcuts import render, redirect
from .forms import PostForm

def create_post(request):
    if request.method == 'POST':
        # The user submitted data
        form = PostForm(request.POST)
        if form.is_valid(): # Validates data against the Model constraints
            form.save() # Saves to the Database!
            return redirect('post_list')
    else:
        # The user just opened the page, give them an empty form
        form = PostForm()
        
    return render(request, 'blog/post_form.html', {'form': form})
```

**CSRF Protection:**
Whenever you use a POST form in Django, you are required to include `{% csrf_token %}` inside your template's `<form>` tag. Django generates a unique token that prevents **Cross-Site Request Forgery** attacks (someone tricking the user into submitting malicious data to your site via another window).

```html
<form method="POST">
    {% csrf_token %}
    {{ form.as_p }} <!-- Renders the backend form automatically safely! -->
    <button type="submit">Save Post</button>
</form>
```

---

## 3. Class-Based Views (CBVs)
As you write more function-based views (FBVs), you'll notice a lot of repetition. Almost every site needs a view to *List* items, a view to view *Details* of an item, a view to *Create* an item, etc.

Django provides **Class-Based Generic Views** to solve this.

```python
# blog/views.py (Using CBV instead of FBV)
from django.views.generic import ListView
from .models import Post

class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
```
*That's it. This 4-line class does the exact same thing as the function-based view from Phase 1, but handles 404s, pagination, and error checking out of the box.*

### Interview Knowledge Check
*   **Prompt**: What is a CSRF Token and why is it mandatory in Django web forms?
    *   **Answer**: Cross-Site Request Forgery occurs when an authenticated user is tricked into clicking a malicious link that forces their browser to execute an action on your site on their behalf. Django mitigates this by passing a hidden uniquely-generated CSRF token into every form, and rejecting the resulting POST request if the incoming token doesn't match the one the server expects.
*   **Prompt**: Why use Class-Based Views over Function-Based Views?
    *   **Answer**: Function-Based views allow for explicit, highly-readable control over the exact request flow. However, Class-Based Views encourage code reuse via mixins, and drastically reduce boilerplate for standard CRUD operations (Create, Retrieve, Update, Delete) through generic classes like `CreateView`, `ListView`, and `UpdateView`.
