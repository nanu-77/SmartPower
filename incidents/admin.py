
from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):

    list_display = (
        'complaint_id',
        'consumer_name',
        'category',
        'priority',
        'status',
        'sla_deadline',
        'sla_status',
        'created_at'
    )

    list_filter = (
        'priority',
        'status',
        'category'
    )

    search_fields = (
        'consumer_name',
        'consumer_id',
        'email',
        'location'
    )

    list_editable = ('priority', 'status')

    ordering = ('-created_at',)

    readonly_fields = (
        'created_at',
        'resolved_at',
        'sla_deadline',
        'sla_status'
    )

    def complaint_id(self, obj):
        return f"SP-{obj.id}"

    complaint_id.short_description = 'Complaint ID'


admin.site.site_header = "SmartPower Administration"
admin.site.site_title = "SmartPower Admin"
admin.site.index_title = "ITSM Management Dashboard"
