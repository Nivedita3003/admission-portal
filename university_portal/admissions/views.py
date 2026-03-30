from django.shortcuts import render, redirect
from .models import Application

def index(request):
    return render(request, 'admissions/index.html')

def apply(request):
    if request.method == 'POST':
        # When user submits the form — SAVE to database
        Application.objects.create(
            full_name = request.POST.get('full_name'),
            email     = request.POST.get('email'),
            phone     = request.POST.get('phone'),
            course    = request.POST.get('course'),
        )
        return redirect('success')   # go to thank-you page

    # When user just visits the page — SHOW the form
    return render(request, 'admissions/apply.html')

def success(request):
    return render(request, 'admissions/success.html')
