from django.db import models

class BibleVerse(models.Model):
    verse = models.CharField(max_length=500)
    reference = models.CharField(max_length=100)
    date = models.DateField(unique=True)

    def __str__(self):
        return f"{self.reference} - {self.date}"