from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    label = 'core'

    def ready(self):
        import os
        os.environ['DJANGO_TAILWIND_APP'] = 'core'