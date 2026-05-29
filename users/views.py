from django.urls import reverse_lazy
from django.views.generic.edit import FormView, CreateView
from django.core.mail import send_mail
from django.contrib.auth import login
from .forms import UserCreationForm


class RegisterView(CreateView):
    template_name = 'users/register.html'
    form_class = UserCreationForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        self.send_welcome_email(user.email)
        return super().form_valid(form)

    def send_welcome_email(self, user_email):
        subject = 'Добро пожаловать в наш сервис'
        message = 'Спасибо, что зарегистрировались в нашем сервисе!'
        from_email = 'Rakhmankulova1991@ya.ru'
        recipient_list = [user_email]
        send_mail(subject, message, from_email, recipient_list)
