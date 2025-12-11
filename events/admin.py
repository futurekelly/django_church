# events/admin.py
from django.contrib import admin
from .models import Event

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date', 'get_attendees_count')
    list_filter = ('date',)
    search_fields = ('title', 'description')
    
    def get_attendees_count(self, obj):
        return obj.attendees.count()
    get_attendees_count.short_description = 'Attendees'