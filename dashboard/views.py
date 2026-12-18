
from django.shortcuts import render
from django.contrib.admin.views.decorators import staff_member_required
from incidents.models import Complaint


def home(request):
    return render(request, 'index.html')


@staff_member_required
def analytics(request):
    complaints = Complaint.objects.all()

    context = {
        'total': complaints.count(),
        'pending': complaints.filter(status='Pending').count(),
        'in_progress': complaints.filter(status='In Progress').count(),
        'resolved': complaints.filter(status='Resolved').count(),
        'critical': complaints.filter(priority='P1').exclude(status='Resolved').count(),
        'breached': sum(1 for c in complaints if c.sla_status == 'SLA Breached'),
        'complaints': complaints.order_by('-created_at')[:10],
    }

    return render(request, 'analytics.html', context)


def outages(request):
    return render(request, 'service.html', {
        'title': 'Power Outage Management',
        'icon': '⚡',
        'description': 'Sample outage information.',
        'headers': ['Area', 'Status', 'Restoration'],
        'rows': [
            ['Kengeri', 'Under Maintenance', '2 Hours'],
            ['Ashok Nagar', 'Restoring', '1 Hour'],
            ['Richmond Town', 'Normal Supply', 'N/A'],
        ]
    })


def smart_meter(request):
    return render(request, 'service.html', {
        'title': 'Smart Meter Monitoring',
        'icon': '📊',
        'description': 'Simulated meter information.',
        'headers': ['Meter ID', 'Status', 'Reading'],
        'rows': [
            ['SM-1001', 'Online', '245 kWh'],
            ['SM-1002', 'Offline', 'Unavailable'],
            ['SM-1003', 'Online', '180 kWh'],
        ]
    })


def billing(request):
    return render(request, 'service.html', {
        'title': 'Electricity Billing',
        'icon': '🧾',
        'description': 'Sample billing information.',
        'headers': ['Consumer ID', 'Amount', 'Status'],
        'rows': [
            ['C1001', 'Rs. 850', 'Paid'],
            ['C1002', 'Rs. 1250', 'Pending'],
        ]
    })


def support(request):
    return render(request, 'service.html', {
        'title': 'Consumer Support',
        'icon': '🎧',
        'description': 'Electricity service assistance.',
        'headers': ['Issue', 'Assistance'],
        'rows': [
            ['Billing Error', 'Register Complaint'],
            ['Meter Fault', 'Request Inspection'],
            ['Power Outage', 'Report Issue'],
        ]
    })
