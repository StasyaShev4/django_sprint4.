from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

from core.models import WorkPublished


User = get_user_model()


class PublishedQuerySet(models.QuerySet):
    """Менеджер публикации."""

    def published(self):
        return self.select_related(
            'category',
            'location',
            'author'
        ).filter(
            pub_date__lte=timezone.now(),
            is_published=True,
            category__is_published=True
        )


class Location(WorkPublished):
    """Модель местоположения"""

    name: models.CharField = models.CharField('Название места', max_length=256)

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        return self.name


class Category(WorkPublished):
    """Модель категории"""

    title: models.CharField = models.CharField('Заголовок', max_length=256)
    description: models.TextField = models.TextField('Описание')
    slug: models.SlugField = models.SlugField(
        unique=True,
        verbose_name='Идентификатор',
        help_text=(
            'Идентификатор страницы для URL; разрешены символы латиницы, '
            'цифры, дефис и подчёркивание.'
        )
    )

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title


class Comment(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        verbose_name='Автор комментария'
    )
    post = models.ForeignKey(
        'Post',
        related_name='comments',
        on_delete=models.CASCADE,
        null=True
    )
    text = models.TextField(
        verbose_name='Текст'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text


class Post(WorkPublished):
    """Модель публикации"""

    title: models.CharField = models.CharField(
        max_length=256,
        verbose_name='Заголовок'
    )
    text: models.TextField = models.TextField(
        verbose_name='Текст',
    )
    pub_date: models.DateTimeField = models.DateTimeField(
        verbose_name='Дата и время публикации',
        help_text='Если установить дату и время в будущем'
                  ' — можно делать отложенные публикации.'
    )
    author: models.ForeignKey = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации'
    )
    location: models.ForeignKey = models.ForeignKey(
        'Location',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Местоположение'
    )
    category: models.ForeignKey = models.ForeignKey(
        'Category',
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Категория'
    )
    image = models.ImageField(
        upload_to='blogs_images', null=True, blank=True,
        verbose_name='Фото'
    )

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
        ordering = ['-pub_date']

    def __str__(self):
        return self.title
