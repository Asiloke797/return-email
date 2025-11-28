from django.urls import path
from .views import register, thankyou
from django.contrib.auth.views import LoginView

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('thankyou/', thankyou, name='thankyou'),

]