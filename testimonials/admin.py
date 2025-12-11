from django.contrib import admin
from .models import Testimonial

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('author', 'created_at', 'expires_at', 'is_active')
    list_filter = ('created_at', 'expires_at')
    readonly_fields = ('expires_at',)