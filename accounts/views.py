from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from .forms import RegistrationForm, LoginForm, ProfileForm
from .models import Profile
from django.utils.http import url_has_allowed_host_and_scheme


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(
                user=user,
                phone=form.cleaned_data['phone'],
                image=form.cleaned_data['image']
            )
            messages.success(request, 'حساب ساخته شد. حالا وارد شوید.')
            return redirect('accounts:login')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {
        'form': form
    })


def login_view(request):
    if request.user.is_authenticated:
        if request.method == 'POST' and 'logout' in request.POST:
            logout(request)
            return redirect('accounts:login')

        profile, _ = Profile.objects.get_or_create(user=request.user)
        if request.method == 'POST':
            form = ProfileForm(request.POST, request.FILES, instance=profile)
            if form.is_valid():
                form.save()
                messages.success(request, 'پروفایل ذخیره شد.')
                if request.headers.get('X-Requested-With') != 'XMLHttpRequest':
                    return redirect('accounts:login')
                form = ProfileForm(instance=profile)
        else:
            form = ProfileForm(instance=profile)
    else:
        form = LoginForm(request, data=request.POST if request.method == 'POST' else None)
        if request.method == 'POST' and form.is_valid():
            login(request, form.get_user())
            target = request.GET.get('next')
            if url_has_allowed_host_and_scheme(target, {request.get_host()}):
                return redirect(target)
            return redirect('accounts:login')

    return render(request, 'login.html', {'form': form})
