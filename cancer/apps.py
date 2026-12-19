from django.apps import AppConfig


class cancerConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'cancer'
def ready(self):
    import yourapp.signals
