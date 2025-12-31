from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import JobApplication
from .forms import JobApplicationForm

@login_required
def dashboard(request):
    status = request.GET.get('status')

    applications = JobApplication.objects.filter(user=request.user)

    if status:
        applications = applications.filter(status=status)

    return render(
        request,
        'dashboard.html',
        {
            'applications': applications,
            'selected_status': status,
        }
    )


@login_required
def add_application(request):
    if request.method == 'POST':
        form = JobApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            return redirect('dashboard')
    else:
        form = JobApplicationForm()

    return render(request, 'add_application.html', {'form': form})

@login_required
def edit_application(request, id):
    application = get_object_or_404(
        JobApplication,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = JobApplicationForm(instance=application)

    return render(
        request,
        'edit_application.html',
        {'form': form}
    )

@login_required
def delete_application(request, id):
    application = get_object_or_404(
        JobApplication,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        application.delete()
        return redirect('dashboard')

    return render(
        request,
        'delete_application.html',
        {'application': application}
    )
