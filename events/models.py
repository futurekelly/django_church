from django.db import models
from accounts.models import CustomUser

class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date = models.DateTimeField()
    image = models.ImageField(upload_to='events/', blank=True)
    attendees = models.ManyToManyField(CustomUser, blank=True)

    class Meta:
        ordering = ['-date']

    def __str__(self):
        return self.title