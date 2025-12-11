#from django.contrib import admin

# Register your models here.
# core/admin.py – no models here, but Django likes the file to exist
# Just leave it empty or put:
# pass
from django.contrib import admin
from .models import KidsLesson

@admin.register(KidsLesson)
class KidsLessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'week', 'uploaded_at')
    search_fields = ('title', 'week')