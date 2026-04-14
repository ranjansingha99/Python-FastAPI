# Phase 5: Production & Scaling

Your code works perfectly on `http://127.0.0.1:8000/`. When you upload it to a server, everything will break. The environment for **development** versus **production** is radically different.

## 1. Web Servers (WSGI and ASGI)
`python manage.py runserver` is a single-threaded tool strictly for local development. It cannot handle concurrent traffic securely. 

In production, you use an enterprise-grade Application Server like **Gunicorn**:
`gunicorn demo_project.wsgi:application`

Gunicorn spins up multiple "workers" (essentially running your app X times in parallel on the server's CPU cores) to handle dozens of simultaneous requests safely.

Often, Gunicorn is placed behind a Reverse Proxy like **Nginx**. Nginx stands at the front of your server to handle raw HTTP/HTTPS traffic, block bad IPs, and rapidly serve static files, offloading those tasks from Gunicorn/Python so your app focuses purely on backend logic.

## 2. Managing Static & Media Files
- **Static Files**: Files baked into your code (CSS, JS, logo images).
- **Media Files**: Files uploaded by your users via the app (Profile pictures, PDFs).

In development, Django serves static files for you automatically. In production (`DEBUG=False`), Django explicitly **refuses** to serve static files. Serving huge `.jpg` files using python logic is inherently slow. 
*   **The Fix**: You generally run `python manage.py collectstatic`, which copies all static assets into a single folder. You then configure Nginx to route `/static/...` requests directly to that folder, bypassing Python entirely.
*   **Whitenoise**: A popular Python library that attaches to your Middleware to serve Static Files efficiently overriding this problem, allowing deployment on simple PaaS providers like Render/Heroku without manual Nginx configuration.

## 3. Database Selection
Django uses SQLite (`db.sqlite3`) locally. It is a file-based database, meaning it doesn't support concurrent writes well.

In production, you must swap your `settings.py > DATABASES` configuration to point to a production-grade relational database server like **PostgreSQL** or MySQL. This ensures data integrity, speed, and advanced data types (like JSONFields).

## 4. Caching
If your database queries are taking too long on high-traffic pages, don't execute them!

Django has robust Caching built-in. By spinning up a **Redis** or **Memcached** server alongside your database, Django can store the HTML output of a View (or the raw JSON response of an API) entirely in RAM.

```python
# Cache this entire view for 15 minutes!
from django.views.decorators.cache import cache_page

@cache_page(60 * 15)
def high_traffic_dashboard(request):
    # This expensive query will only run once every 15 minutes.
    data = ComplexModel.objects.heavy_math_calculation() 
    return render(request, 'dashboard.html', {'data': data})
```

## 5. Background Tasks (Celery)
HTTP requests are synchronous. A user clicks "Generate PDF Report" (which takes 30 seconds). Unless configured correctly, their browser will hang with a spinning wheel, and if it times out, the server crashes.

**The Solution**: Offload heavy work to a background queue.
**The Tech Stack**: Celery + Redis.
1. The user clicks "Generate Report".
2. Django View instantly says "Task Accepted!" and returns an HTTP 200 response. The user sees a "Processing..." screen.
3. Django sent a message to the Redis message broker: "Hey, someone please run `generate_pdf(user_id=5)`".
4. A separate background worker process application called **Celery** reads that message from Redis and begins generating the PDF quietly in the background without affecting web traffic.

---

### Interview Knowledge Check
*   **Prompt**: Your API takes 15 seconds to return data when a user hits the `/export-data/` endpoint. How do you scale this for production?
    *   **Answer**: Long-running synchronous operations block web workers and degrade the user experience. I would implement an asynchronous task queue using Celery and Redis/RabbitMQ. The endpoint will instantly return an HTTP 202 Accepted and a `task_id`. The heavy processing is dispatched to a background Celery worker. The client can either poll a status endpoint using that `task_id` or consume a WebSocket server to get notified when the data export is complete.
*   **Prompt**: Explain the difference between WSGI and ASGI in Django.
    *   **Answer**: WSGI (Web Server Gateway Interface) is the traditional, synchronous Python standard for web servers (like Gunicorn) communicating with web applications, processing requests linearly. ASGI (Asynchronous Server Gateway Interface) is the spiritual successor, handling both standard requests and asynchronous, event-driven protocols like WebSockets allowing non-blocking I/O operations and scaling for real-time applications. Django historically used WSGI, but robustly supports ASGI as of version 3.0.
