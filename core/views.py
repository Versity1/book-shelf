from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
# send email
from django.core.mail import send_mail


# Create your views here.
def home(request):
    subject = 'Hello from Django'
    message = 'This is a test email sent from a Django application.'
    from_email = 'admin@gmail.com' # Uses the configured EMAIL_HOST_USER
    recipient_list = ['to_address@example.com'] # List of recipient emails
    send_mail(
        subject,
        message,
        from_email,
        recipient_list = ['lewiss@gmail.com'],
        fail_silently=False, # Set to False to raise exceptions for errors
    )
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')


def blog(request):
    return render(request, 'blog.html')

def register(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        email = request.POST.get("email")

        if password != confirm_password:
            return HttpResponse("Passwords do not match.")

        if User.objects.filter(username=username).exists():
            return HttpResponse("Username already exists.")

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        subject = 'Welcome to django'
        message = 'This is a test email sent from a Django application.'
        from_email = 'admin@gmail.com' # Uses the configured EMAIL_HOST_USER
        recipient_list = ['to_address@example.com'] # List of recipient emails
        send_mail(
            subject,
            message,
            from_email,
            recipient_list = ['lewiss@gmail.com'],
            fail_silently=False, # Set to False to raise exceptions for errors
        )
        return redirect("home")
    return render(request, 'register.html')