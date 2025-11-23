from django.shortcuts import render, redirect
from django.contrib import messages
from django.views import View
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout as auth_logout
from .forms import RegisterForm, ProfileUpdateForm
from .models import Profile
from delivery.models import DeliveryPerson

class RegisterView(View):
    def get(self, request):
        form = RegisterForm()
        return render(request, 'register.html', {'form': form})
    
    def post(self, request):
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            role = form.cleaned_data['role']

            if role == "owner":
                Profile.objects.create(user=user, is_restaurant_owner=True)
            elif role == "delivery":
                Profile.objects.create(user=user)
                DeliveryPerson.objects.create(user=user)
            else:
                Profile.objects.create(user=user)

            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('login')
        
        return render(request, 'register.html', {'form': form})

@login_required
def ProfileView(request):
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully.')
            return redirect('profile')
    else:
        form = ProfileUpdateForm(instance=profile)

    return render(request, 'profile.html', {'form': form, 'profile': profile})


def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect('login')
