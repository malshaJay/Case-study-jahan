from django.db import models
from django.dispatch import receiver
from django.db.models.signals import post_save
from users.models import BaseUser

class UserPreference(models.Model):
    class NotificationFrequency(models.TextChoices):
        DAILY = 'daily', 'Daily'
        WEEKLY = 'weekly', 'Weekly'
        MONTHLY = 'monthly', 'Monthly'
    
    class ThemeChoice(models.TextChoices):
        LIGHT = "light", "Light"
        DARK = "dark", "Dark"
        SYSTEM = "system", "System"

    user = models.OneToOneField(BaseUser, on_delete=models.CASCADE, related_name="preference")

    # Notification Settings
    email_notifications = models.BooleanField(default=True)
    push_notifications = models.BooleanField(default=False)
    notification_frequency = models.CharField(
        max_length=10,
        choices=NotificationFrequency.choices,
        default=NotificationFrequency.WEEKLY
    )

    # Theme Settings
    theme_color = models.CharField(max_length=10, default=ThemeChoice.LIGHT, choices=ThemeChoice.choices)
    font = models.CharField(max_length=20, default='default')
    layout = models.CharField(max_length=20, default='standard')

    # Privacy Settings
    profile_visibility = models.BooleanField(default=True)
    data_sharing = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} Preferences"


@receiver(post_save, sender=BaseUser)
def create_user_preferences(sender, instance:BaseUser, **kwargs):
    try:
        user = instance
        user = UserPreference.objects.create(user=user)
    except:
        pass