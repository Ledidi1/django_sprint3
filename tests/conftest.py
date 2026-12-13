from datetime import timedelta

import pytest
from django.contrib.auth import get_user_model
from django.utils import timezone

from blog.models import Category, Location, Post


@pytest.fixture
def user(db):
    """Автор публикаций."""
    return get_user_model().objects.create_user(
        username='author',
        password='secret-password',
        email='author@example.com',
    )


@pytest.fixture
def category(db):
    """Категория, с которой публикации видны на сайте."""
    return Category.objects.create(
        title='Путешествия',
        description='Истории о поездках.',
        slug='travel',
    )


@pytest.fixture
def unpublished_category(db):
    """Категория, снятая с публикации."""
    return Category.objects.create(
        title='Архив',
        description='Скрытая категория.',
        slug='archive',
        is_published=False,
    )


@pytest.fixture
def location(db):
    """Местоположение, с которым публикации видны на сайте."""
    return Location.objects.create(name='Москва')


@pytest.fixture
def unpublished_location(db):
    """Местоположение, снятое с публикации."""
    return Location.objects.create(
        name='Санкт-Петербург',
        is_published=False,
    )


@pytest.fixture
def post_factory(user, category, location):
    """Фабрика публикаций: по умолчанию создаёт видимую публикацию."""

    def create_post(**kwargs):
        defaults = {
            'title': 'Заголовок публикации',
            'text': 'Текст публикации.',
            'pub_date': timezone.now() - timedelta(days=1),
            'author': user,
            'category': category,
            'location': location,
            'is_published': True,
        }
        defaults.update(kwargs)
        return Post.objects.create(**defaults)

    return create_post


@pytest.fixture
def post(post_factory):
    """Готовая публикация, видимая на сайте."""
    return post_factory()
