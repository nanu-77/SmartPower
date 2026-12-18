
from django.db import models
from django.utils import timezone
from datetime import timedelta


class Complaint(models.Model):

    CATEGORY_CHOICES = [
        ('Billing Error', 'Billing Error'),
        ('Power Outage', 'Power Outage'),
        ('Meter Fault', 'Meter Fault'),
        ('Voltage Issue', 'Voltage Issue'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    PRIORITY_CHOICES = [
        ('P1', 'P1 - Critical'),
        ('P2', 'P2 - High'),
        ('P3', 'P3 - Normal'),
    ]

    consumer_name = models.CharField(max_length=100)
    consumer_id = models.CharField(max_length=30)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    location = models.CharField(max_length=200)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    priority = models.CharField(
        max_length=2,
        choices=PRIORITY_CHOICES,
        default='P3'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    resolved_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def save(self, *args, **kwargs):

        if self._state.adding:
            if self.category in ['Power Outage', 'Voltage Issue']:
                self.priority = 'P2'
            else:
                self.priority = 'P3'

        if self.status == 'Resolved':
            if self.resolved_at is None:
                self.resolved_at = timezone.now()
        else:
            self.resolved_at = None

        super().save(*args, **kwargs)

    @property
    def sla_deadline(self):
        hours = {
            'P1': 4,
            'P2': 24,
            'P3': 72
        }

        return self.created_at + timedelta(
            hours=hours.get(self.priority, 72)
        )

    @property
    def sla_status(self):

        if self.status == 'Resolved':
            if self.resolved_at is None:
                return 'Resolution Time Unknown'

            if self.resolved_at <= self.sla_deadline:
                return 'Resolved Within SLA'

            return 'Resolved After SLA'

        if timezone.now() > self.sla_deadline:
            return 'SLA Breached'

        return 'Within SLA'

    def __str__(self):
        return f"SP-{self.id} - {self.category}"
