
from django.shortcuts import render
from .forms import ComplaintForm
from .models import Complaint


def register_complaint(request):
    complaint = None

    if request.method == 'POST':
        form = ComplaintForm(request.POST)

        if form.is_valid():
            complaint = form.save()
            form = ComplaintForm()
    else:
        form = ComplaintForm()

    return render(request, 'complaint.html', {
        'form': form,
        'complaint': complaint
    })


def track_complaint(request):
    complaint = None
    error = None

    if request.method == 'POST':
        complaint_id = request.POST.get('complaint_id', '').strip()
        email = request.POST.get('email', '').strip()

        try:
            complaint_id = int(
                complaint_id.upper().removeprefix('SP-')
            )

            complaint = Complaint.objects.filter(
                id=complaint_id,
                email__iexact=email
            ).first()

            if complaint is None:
                error = "Complaint not found. Check your details."

        except (ValueError, OverflowError):
            error = "Enter a valid complaint ID."

    return render(request, 'track.html', {
        'complaint': complaint,
        'error': error
    })
