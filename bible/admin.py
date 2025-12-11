from django.contrib import admin
from .models import BibleVerse

@admin.register(BibleVerse)
class BibleVerseAdmin(admin.ModelAdmin):
    list_display = ('date', 'reference', 'verse')
    list_filter = ('date',)
    search_fields = ('reference', 'verse')