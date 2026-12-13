from django.shortcuts import render

posts = [
    {
        'id': 1,
        'location': 'Остров отчаянья',
        'date': '30 сентября 1659 года',
        'category': 'Путешествия',
        'title': 'Пятница, или Дикарь',
        'text': 'Сегодня был тяжёлый день. Я потерял счёт времени.',
    },
    {
        'id': 2,
        'location': 'Планета Земля',
        'date': '1 января 2023 года',
        'category': 'Кино',
        'title': 'Всё об фильме «Один дома»',
        'text': 'В этом году фильм празднует юбилей.',
    },
]


def index(request):
    """Главная страница: лента публикаций."""
    template = 'blog/index.html'
    context = {'posts': posts}
    return render(request, template, context)
