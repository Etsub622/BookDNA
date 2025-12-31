from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from django.db import IntegrityError
from django.http import HttpResponse
from .models import BetaApplication
from .forms import BetaApplicationForm

def home(request):

    if request.method == 'POST':
        form = BetaApplicationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']

            try:
                application = BetaApplication.objects.create(
                    email=email,
                    confirmed=False)
              
                token = application.generate_confirmation_token()

                confirmation_url = request.build_absolute_uri(
                    reverse('confirm_email', args=[token])
                )

                send_mail(
                    subject='Book DNA: Confirm your application.',
                    message=f"""Hello fellow bookworm,

To confirm your email address for the Book DNA beta, please click here:

{confirmation_url}

Thanks,
Ben""",
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[email],
                    fail_silently=False,
                )

                return redirect('confirmation_sent')
            except IntegrityError:
                return HttpResponse('That email is already on the waitlist. You can request with another email.')
    else:
        form = BetaApplicationForm()


    return render(request, 'waitlist/home.html', {'form': form})


def confirmation_sent(request):
    return render(request, 'waitlist/confirmation_sent.html')


def confirm_email(request, token):

    try:
        application = BetaApplication.objects.get(confirmation_token=token)
        application.confirm()
        return render(request, 'waitlist/confirmed.html')

    except BetaApplication.DoesNotExist:
        messages.error(request, 'Invalid confirmation link.')
        return redirect('home')
