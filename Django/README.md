# Django Tutorial

Welcome to the Django Tutorial space!

This directory is designed to introduce you to the core structure and philosophy of Django, a high-level Python Web framework that encourages rapid development and clean, pragmatic design.

## What is inside?

- **`Django_Roadmap.md`**: A comprehensive guide outlining the phases of learning Django, from MVC fundamentals to building REST APIs and deploying to production.
- **`demo_project/`**: A fully functional, annotated Django project.

## How to use the `demo_project`

The `demo_project` contains a simple app called `blog`. It's built to be **read** rather than just executed. The code files are sprinkled with comments explaining *why* things are the way they are.

### Recommended Reading Order:
1. `demo_project/settings.py` - See how a Django project is configured.
2. `demo_project/urls.py` - See how incoming web requests are routed.
3. `blog/models.py` - Understand how Django maps Python to the database.
4. `blog/views.py` - See how business logic operates on requests.
5. `blog/urls.py` - App-level routing.

### Running the Demo Project

If you want to spin it up locally and play with the Admin panel:

1. **Create and activate a virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

2. **Install Django**:
   Ensure you are in the `Django` directory where `requirements.txt` is located.
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Database Migrations**:
   Django uses a local SQLite database by default. We need to create the tables.
   Navigate into the `demo_project` folder:
   ```bash
   cd demo_project
   python manage.py migrate
   ```

4. **Create a Superuser (Admin account)**:
   ```bash
   python manage.py createsuperuser
   ```
   *Follow the prompts (username, email, password).*

5. **Run the Development Server**:
   ```bash
   python manage.py runserver
   ```

6. **Explore**:
   - Open your browser to `http://127.0.0.1:8000/blog/` to see the sample endpoint.
   - Go to `http://127.0.0.1:8000/admin/` and log in with your superuser to manage the database via GUI!
