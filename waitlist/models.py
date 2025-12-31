from django.db import models
from django.utils import timezone
import secrets


class BetaApplication(models.Model):

    email = models.EmailField(unique=True)
    confirmed = models.BooleanField(default=False)
    confirmation_token = models.CharField(max_length=64, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    confirmed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        status = 'Confirmed' if self.confirmed else 'Unconfirmed'
        return f"{self.email} ({status})"

    def generate_confirmation_token(self):
        token = secrets.token_urlsafe(48)
        self.confirmation_token = token
        self.save()
        return token

    def confirm(self):
        self.confirmed = True
        self.confirmed_at = timezone.now()
        self.save()

