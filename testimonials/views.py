# testimonials/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Testimonial
from .forms import TestimonialForm

def testimonial_list(request):
    testimonials = Testimonial.objects.filter(expires_at__gt=timezone.now())
    return render(request, 'testimonials/testimonial_list.html', {'testimonials': testimonials})

@login_required
def create_testimonial(request):
    if request.method == 'POST':
        form = TestimonialForm(request.POST)
        if form.is_valid():
            t = form.save(commit=False)
            t.author = request.user
            t.save()
            return redirect('home')
    else:
        form = TestimonialForm()
    return render(request, 'testimonials/create_testimonial.html', {'form': form})