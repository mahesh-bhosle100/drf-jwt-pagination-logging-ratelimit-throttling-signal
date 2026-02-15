from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Note
from activity.models import ActivityLog

@receiver(post_save, sender=Note)
def create_note_activity(sender, instance, created, **kwargs):
    if created:
        ActivityLog.objects.create(
            user=instance.user,
            action=f"Created note: {instance.title}"
        )
