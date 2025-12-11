# core/models.py
from django.db import models

class KidsLesson(models.Model):
    week = models.CharField(max_length=100, help_text="e.g. Week of Dec 8, 2025")
    title = models.CharField(max_length=200)
    file = models.FileField(upload_to='kids/')
    video_url = models.URLField(blank=True, help_text="YouTube/Vimeo link")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return self.title