from django.contrib.auth.models import AnonymousUser

try:
    from notifications.models import Notification
except Exception:
    Notification = None


def unread_notifications(request):
    """Return unread notification counts under two keys:
    - 'unread_count' (used in templates)
    - 'notification_count' (legacy name some code may expect)

    This function is defensive: it handles cases where the
    notifications app or its user manager isn't available.
    """
    unread_count = 0
    if getattr(request, "user", None) and request.user.is_authenticated:
        # Prefer the user.notifications manager if present (django-notifications-hq)
        try:
            manager = getattr(request.user, "notifications", None)
            if manager is not None and hasattr(manager, "unread"):
                unread_count = manager.unread().count()
            elif Notification is not None:
                unread_count = Notification.objects.filter(recipient=request.user, unread=True).count()
        except Exception:
            # Be conservative: if anything goes wrong, return 0 instead of raising
            unread_count = 0

    return {"unread_count": unread_count, "notification_count": unread_count}
