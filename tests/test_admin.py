import pytest
from django.urls import reverse

from blog.models import Post


@pytest.mark.django_db
def test_admin_index_is_translated(admin_client):
    response = admin_client.get(reverse('admin:index'))
    content = response.content.decode()

    for label in ['Блог', 'Категории', 'Местоположения', 'Публикации']:
        assert label in content


@pytest.mark.django_db
def test_admin_changelists_are_available(admin_client):
    for url_name in [
        'admin:blog_category_changelist',
        'admin:blog_location_changelist',
        'admin:blog_post_changelist',
    ]:
        assert admin_client.get(reverse(url_name)).status_code == 200


@pytest.mark.django_db
def test_admin_post_form_has_russian_labels(admin_client):
    response = admin_client.get(reverse('admin:blog_post_add'))
    content = response.content.decode()

    for label in [
        'Заголовок',
        'Текст',
        'Дата и время публикации',
        'Автор публикации',
        'Местоположение',
        'Категория',
        'Опубликовано',
        'Снимите галочку, чтобы скрыть публикацию.',
    ]:
        assert label in content


@pytest.mark.django_db
def test_admin_requires_category_for_new_post(admin_client, user):
    response = admin_client.post(
        reverse('admin:blog_post_add'),
        {
            'title': 'Публикация без категории',
            'text': 'Текст публикации.',
            'pub_date_0': '2026-01-01',
            'pub_date_1': '12:00:00',
            'author': user.pk,
            'is_published': 'on',
        },
    )

    assert response.status_code == 200
    assert 'category' in response.context['adminform'].form.errors
    assert not Post.objects.filter(title='Публикация без категории').exists()
