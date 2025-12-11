from django.db import models
from django.utils import timezone
from accounts.models import CustomUser

class Testimonial(models.Model):
    author = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    text = models.TextField(max_length=300)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(default=timezone.now() + timezone.timedelta(hours=24))

    def is_active(self):
        return timezone.now() < self.expires_at

    def __str__(self):
        return f"Testimony by {self.author}"