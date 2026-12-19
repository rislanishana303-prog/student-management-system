from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import SignupForm


def signup(request):
    if request.user.is_authenticated:
        return redirect('student_list')

    form = SignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Account created. Please log in.')
        return redirect('login')

    return render(request, 'accounts/auth_form.html',
                  {'form': form, 'title': 'Create an account', 'button': 'Create account'})