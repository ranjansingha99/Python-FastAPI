from django.db import models

# Create your models here.
# A Model is a Python class that represents a Database table.
# Django's ORM reads this class and automatically writes the SQL to create the table.

class Article(models.Model):
    # This creates a VARCHAR column in the database with max length 200.
    title = models.CharField(max_length=200)
    
    # TEXT column. Can be indefinitely long.
    content = models.TextField()
    
    # Automatically records the date and time when the row is created.
    created_at = models.DateTimeField(auto_now_add=True)
    
    # We define a string representation for the object.
    # When we print the object, it will show the title instead of "Article Object(1)".
    def __str__(self):
        return self.title
