# notice/urls.py  ← replace everything with this
from django.urls import path
from notifications import views as notification_views

urlpatterns = [
    path('', notification_views.live_all, name='show_notifications'),           # ← correct view
    path('unread/', notification_views.live_unread, name='unread_notifications'),
    path('mark-as-read/<int:pk>/', notification_views.mark_as_read, name='mark_as_read'),
    path('mark-all-as-read/', notification_views.mark_all_as_read, name='mark_all_as_read'),
]