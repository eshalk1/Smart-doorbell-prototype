from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import DoorbellEvent

@login_required
def dashboard(request):
    events = DoorbellEvent.objects.filter(owner=request.user)
    return render(request, 'events/dashboard.html', {'events': events})

@login_required
def delete_event(request, event_id):
    event = get_object_or_404(DoorbellEvent, id=event_id)
    event.delete()
    return redirect('dashboard')