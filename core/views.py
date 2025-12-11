# core/views.py
from django.shortcuts import render
from django.utils import timezone
from django.contrib.auth.decorators import login_required

from events.models import Event
from bible.models import BibleVerse
from posts.models import Post
from testimonials.models import Testimonial
from core.models import KidsLesson  # This is correct

# Import Notification from the package (not from our notice app)
from notifications.models import Notification


def home(request):
    today = timezone.now().date()
    context = {
        'bible_verse': BibleVerse.objects.filter(date=today).first(),
        'upcoming_events': Event.objects.filter(date__gte=timezone.now()).order_by('date')[:6],
        'active_testimonials': Testimonial.objects.filter(expires_at__gt=timezone.now()),
        'latest_posts': Post.objects.all()[:6],
        'kids_lessons': KidsLesson.objects.all()[:3],
    }
    return render(request, 'core/home.html', context)


@login_required
def notification_list(request):
    notifications = request.user.notifications.all().order_by('-timestamp')[:50]
    # Mark all as read when user visits
    request.user.notifications.unread().update(unread=False)
    return render(request, 'core/notifications.html', {'notifications': notifications})