from django.conf import settings
from django.db import models
from django.core.validators import RegexValidator



class Category(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название категории')
    description = models.TextField(verbose_name='Описание категории', help_text='Введите описание категории')
    def __str__(self):
        return self.name


    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['name', ]



class Product(models.Model):
    name = models.CharField(max_length=150, verbose_name='Наименование', help_text='Введите наименование товара')
    description = models.TextField(verbose_name='Описание товара', help_text='Введите описание товара')
    photo = models.ImageField(upload_to='products/photo', verbose_name='Фото', help_text='Загрузите фото товара')
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        verbose_name='Категория',
        help_text='Введите категорию',
        null=True,
        blank=True,
        related_name='products'
    )
    price = models.FloatField(verbose_name='Цена за покупку', help_text='Введите цену')
    created_at = models.DateTimeField(verbose_name='Дата создания', auto_now_add=True )
    updated_at = models.DateTimeField(verbose_name='Дата изменения', auto_now=True)
    STATUS_CHOICES = [
        ('draft', 'Черновик'),
        ('published', 'Опубликован'),
        ('archived', 'Архивирован'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft'
    )

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='products'
    )

    def __str__(self):
        return f'{self.name} {self.description}'

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукты'
        ordering = ['name', 'category', 'price',]
        permissions = [
            ("can_unpublish_status", "Может отменять публикацию продукта"),
        ]


class Contact(models.Model):
    name = models.CharField(
        max_length=150,
        verbose_name='Имя',
        help_text='Ваше имя'
    )
    phone = models.CharField(
        max_length=20,
        verbose_name='Номер телефона',
        help_text='Введите номер телефона',
        validators=[
            RegexValidator(
                regex=r'^\\+?1?\\d{9,15}$',
                message="Номер телефона должен быть в формате: '+999999999'. До 15 цифр."
            )
        ]
    )
    message = models.TextField(
        verbose_name='Сообщение',
        help_text='Введите сообщение'
    )
