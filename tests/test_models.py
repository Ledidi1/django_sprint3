import pytest
from django.db import models

from blog.models import Category, Location, Post


@pytest.mark.parametrize(
    'model, field_name, max_length',
    [
        (Post, 'title', 256),
        (Category, 'title', 256),
        (Location, 'name', 256),
    ],
)
def test_string_fields_max_length(model, field_name, max_length):
    field = model._meta.get_field(field_name)
    assert field.max_length == max_length


@pytest.mark.parametrize('model', [Post, Category, Location])
def test_is_published_defaults_to_true(model):
    field = model._meta.get_field('is_published')
    assert field.default is True


@pytest.mark.parametrize('model', [Post, Category, Location])
def test_created_at_is_filled_automatically(model):
    field = model._meta.get_field('created_at')
    assert field.auto_now_add is True


def test_post_author_is_cascade_fk():
    field = Post._meta.get_field('author')
    assert field.remote_field.on_delete is models.CASCADE
    assert field.related_model._meta.label == 'auth.User'


def test_post_location_is_optional_set_null_fk():
    field = Post._meta.get_field('location')
    assert field.remote_field.on_delete is models.SET_NULL
    assert field.null is True
    assert field.blank is True


def test_post_category_is_required_set_null_fk():
    field = Post._meta.get_field('category')
    assert field.remote_field.on_delete is models.SET_NULL
    assert field.null is True
    assert field.blank is False


def test_category_slug_is_unique():
    assert Category._meta.get_field('slug').unique is True


def test_model_strings(post, category, location):
    assert str(post) == post.title
    assert str(category) == category.title
    assert str(location) == location.name
