# bible/views.py
from django.shortcuts import render
from django.utils import timezone
from .models import BibleVerse

def bible_verse(request):
    verse = BibleVerse.objects.filter(date=timezone.now().date()).first()
    return render(request, 'bible/bible_verse.html', {'verse': verse})