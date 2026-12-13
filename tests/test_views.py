from datetime import timedelta

from django.urls import reverse
from django.utils import timezone


def test_index_returns_200(client, post_factory):
    post_factory()
    response = client.get(reverse('blog:index'))
    assert response.status_code == 200


def test_index_shows_only_available_posts(client, post_factory):
    visible = post_factory(title='Видимая публикация')
    post_factory(
        title='Будущая публикация',
        pub_date=timezone.now() + timedelta(days=1),
    )
    post_factory(title='Снятая с публикации', is_published=False)

    response = client.get(reverse('blog:index'))

    assert list(response.context['post_list']) == [visible]


def test_index_hides_posts_of_unpublished_category(
    client,
    post_factory,
    unpublished_category,
):
    visible = post_factory(title='Видимая публикация')
    post_factory(title='Скрытая публикация', category=unpublished_category)

    response = client.get(reverse('blog:index'))

    assert list(response.context['post_list']) == [visible]


def test_index_shows_five_latest_posts(client, post_factory):
    now = timezone.now()
    posts = [
        post_factory(
            title=f'Публикация {number}',
            pub_date=now - timedelta(days=number),
        )
        for number in range(1, 8)
    ]

    response = client.get(reverse('blog:index'))

    assert [post.title for post in response.context['post_list']] == [
        'Публикация 1',
        'Публикация 2',
        'Публикация 3',
        'Публикация 4',
        'Публикация 5',
    ]
    assert len(posts) == 7


def test_index_shows_post_text_and_category(client, post_factory):
    post = post_factory(title='Пятница, или Дикарь', text='Текст публикации.')

    response = client.get(reverse('blog:index'))
    content = response.content.decode()

    assert post.title in content
    assert post.text in content
    assert post.category.title in content


def test_category_page_shows_only_posts_of_category(
    client,
    category,
    post_factory,
    unpublished_category,
):
    visible = post_factory(title='Публикация категории', category=category)
    post_factory(
        title='Публикация другой категории',
        category=unpublished_category,
    )
    post_factory(
        title='Будущая публикация категории',
        category=category,
        pub_date=timezone.now() + timedelta(days=1),
    )
    post_factory(
        title='Снятая с публикации в категории',
        category=category,
        is_published=False,
    )

    response = client.get(
        reverse('blog:category_posts', args=[category.slug]),
    )

    assert response.status_code == 200
    assert list(response.context['post_list']) == [visible]
    assert response.context['category'] == category


def test_category_page_returns_404_for_unpublished_category(
    client,
    unpublished_category,
):
    response = client.get(
        reverse('blog:category_posts', args=[unpublished_category.slug]),
    )

    assert response.status_code == 404


def test_category_page_returns_404_for_unknown_slug(client, db):
    response = client.get(reverse('blog:category_posts', args=['unknown']))

    assert response.status_code == 404


def test_post_detail_returns_200(client, post_factory):
    post = post_factory()

    response = client.get(reverse('blog:post_detail', args=[post.pk]))

    assert response.status_code == 200
    assert response.context['post'] == post


def test_post_detail_returns_404_for_future_post(client, post_factory):
    post = post_factory(pub_date=timezone.now() + timedelta(days=1))

    response = client.get(reverse('blog:post_detail', args=[post.pk]))

    assert response.status_code == 404


def test_post_detail_returns_404_for_unpublished_post(client, post_factory):
    post = post_factory(is_published=False)

    response = client.get(reverse('blog:post_detail', args=[post.pk]))

    assert response.status_code == 404


def test_post_detail_returns_404_for_unpublished_category(
    client,
    post_factory,
    unpublished_category,
):
    post = post_factory(category=unpublished_category)

    response = client.get(reverse('blog:post_detail', args=[post.pk]))

    assert response.status_code == 404


def test_post_detail_returns_404_for_missing_post(client, db):
    response = client.get(reverse('blog:post_detail', args=[999]))

    assert response.status_code == 404


def test_post_detail_shows_default_location(client, post_factory):
    post = post_factory(location=None)

    response = client.get(reverse('blog:post_detail', args=[post.pk]))
    content = response.content.decode()

    assert 'Планета Земля' in content
    assert post.text in content


def test_post_with_unpublished_location_is_visible(
    client,
    post_factory,
    unpublished_location,
):
    post = post_factory(location=unpublished_location)

    detail = client.get(reverse('blog:post_detail', args=[post.pk]))
    index = client.get(reverse('blog:index'))

    assert detail.status_code == 200
    assert unpublished_location.name in detail.content.decode()
    assert list(index.context['post_list']) == [post]
