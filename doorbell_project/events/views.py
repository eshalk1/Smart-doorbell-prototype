from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import DoorbellEvent

@login_required
def dashboard(request):
    events = DoorbellEvent.objects.all()
    return render(request, 'events/dashboard.html', {'events': events})