# tasks/models.py
from django.db import models


class Category(models.Model):
    """
    Represents a task category (e.g., Work, Personal, Shopping)
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Categories"  # Otherwise Django shows "Categorys"
        ordering = ['name']  # Alphabetical order 
    def __str__(self):
        return self.name

class Task(models.Model):
    """
    Represents a single task in our task manager
    """
    title = models.CharField(max_length=200, help_text="Task title")
    description = models.TextField(blank=True, default='')
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='tasks'
    )
    
    def __str__(self):
        return self.title

    class Meta:
        ordering = ['-created_at']  # Newest tasks first
        verbose_name = "Tasks" # Correct plural form

