from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

MAX_LENGTH = 256
HELP_TEXT_IS_PUBLISHED = 'Снимите галочку, чтобы скрыть публикацию.'
HELP_TEXT_SLUG = (
    'Идентификатор страницы для URL; разрешены символы латиницы, '
    'цифры, дефис и подчёркивание.'
)
HELP_TEXT_PUB_DATE = (
    'Если установить дату и время в будущем — можно делать отложенные '
    'публикации.'
)


class Category(models.Model):
    """Тематическая категория, объединяющая публикации по теме."""

    title = models.CharField('Заголовок', max_length=MAX_LENGTH)
    description = models.TextField('Описание')
    slug = models.SlugField(
        'Идентификатор',
        unique=True,
        help_text=HELP_TEXT_SLUG,
    )
    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text=HELP_TEXT_IS_PUBLISHED,
    )
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.title


class Location(models.Model):
    """Географическая метка, к которой относится публикация."""

    name = models.CharField('Название места', max_length=MAX_LENGTH)
    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text=HELP_TEXT_IS_PUBLISHED,
    )
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'

    def __str__(self):
        return self.name


class Post(models.Model):
    """Публикация блога."""

    title = models.CharField('Заголовок', max_length=MAX_LENGTH)
    text = models.TextField('Текст')
    pub_date = models.DateTimeField(
        'Дата и время публикации',
        help_text=HELP_TEXT_PUB_DATE,
    )
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        verbose_name='Автор публикации',
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name='Местоположение',
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name='Категория',
    )
    is_published = models.BooleanField(
        'Опубликовано',
        default=True,
        help_text=HELP_TEXT_IS_PUBLISHED,
    )
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'

    def __str__(self):
        return self.title
