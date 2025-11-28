from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.core.mail import send_mail
from django.conf import settings
from .forms import UserRegisterForm

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            send_mail(
                subject='Welcome',
                from_email=settings.EMAIL_HOST_USER,
                message = f'Welcome {user.username}! You have successfully registered!',
                recipient_list=[user.email],
                fail_silently=False,
            )
            return redirect(thankyou)
    else:
        form = UserRegisterForm()
    context = {
            'form': form
        }
    return render(request, 'register.html', context)

def thankyou(request):
    return render(request, 'thankyou.html')

