from django.shortcuts import get_object_or_404, render
from django.utils import timezone

from .models import Category, Post

POSTS_ON_INDEX = 5


def available_posts():
    """Публикации, которые должны отображаться на страницах проекта.

    Отбираются посты, у которых одновременно: дата публикации не позже
    текущего момента, стоит флаг «Опубликовано» и категория не снята
    с публикации.
    """
    return Post.objects.select_related(
        'author',
        'category',
        'location',
    ).filter(
        is_published=True,
        pub_date__lte=timezone.now(),
        category__is_published=True,
    )


def index(request):
    """Главная страница: пять последних доступных публикаций."""
    post_list = available_posts().order_by('-pub_date')[:POSTS_ON_INDEX]
    context = {'post_list': post_list}
    return render(request, 'blog/index.html', context)


def category_posts(request, slug):
    """Страница категории со всеми её доступными публикациями."""
    category = get_object_or_404(Category, slug=slug, is_published=True)
    post_list = available_posts().filter(
        category=category,
    ).order_by('-pub_date')
    context = {'category': category, 'post_list': post_list}
    return render(request, 'blog/category.html', context)


def post_detail(request, pk):
    """Страница отдельной публикации."""
    post = get_object_or_404(available_posts(), pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})
