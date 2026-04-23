from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField(max_length=200)
    desc  = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    create_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title