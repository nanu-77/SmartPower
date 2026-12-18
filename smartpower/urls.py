
from django.contrib import admin
from django.urls import path
from dashboard.views import (
    home, analytics, outages,
    smart_meter, billing, support
)
from incidents.views import register_complaint, track_complaint

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('complaint/', register_complaint, name='register_complaint'),
    path('track/', track_complaint, name='track_complaint'),
    path('analytics/', analytics, name='analytics'),
    path('outages/', outages, name='outages'),
    path('smart-meter/', smart_meter, name='smart_meter'),
    path('billing/', billing, name='billing'),
    path('support/', support, name='support'),
]
