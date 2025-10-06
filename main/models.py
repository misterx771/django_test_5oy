from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    deadline = models.DateField()
    is_completed = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Task"
        verbose_name_plural = "Task"
    
    def __str__(self):
        return f"{self.title}"
    
    