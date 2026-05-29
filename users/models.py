from django.contrib.auth.models import AbstractUser, UserManager
from django.db import models

class User(AbstractUser):
    username = models.CharField(
        max_length=50,
        verbose_name='Имя',
        help_text='Введите имя',
        blank=True,
        null=True)
    email = models.EmailField(
        unique=True,
        verbose_name='Email'
    )
    phone_number = models.CharField(
        max_length=15,
        verbose_name='Телефон',
        help_text='Введите номер телефона',
        blank=True,
        null=True)

    tg_name = models.CharField(
        max_length=50,
        verbose_name='Ник телеграмма',
        blank=True, null=True,
        help_text='Введите ник телеграмма'
    )
    avatar = models.ImageField(
        upload_to='users/avatars/',
        blank=True,
        null=True,
        verbose_name='Аватар',
        help_text='Загрузите свой аватар'
    )
    country = models.CharField(
        max_length=100,
        blank=True,
        null=True,
        verbose_name='Страна',
        help_text='Укажите страну'
    )


    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'


    def __str__(self):
        return self.email