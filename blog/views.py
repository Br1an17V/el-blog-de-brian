from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms import CommentForm

def article_list(request):
    # Obtiene todos los artículos (ya ordenados por fecha según Meta)
    articles = Article.objects.all()
    return render(request, 'blog/article_list.html', {'articles': articles})

def article_detail(request, pk):
    # Busca el artículo por su id o devuelve 404 si no existe
    # article = get_object_or_404(Article, pk=pk)
    # return render(request, 'blog/article_detail.html', {'article': article})

    # Versión extendida
    article = get_object_or_404(Article, pk=pk)
    comments = article.comments.all().order_by('created_at')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            # Crea un objeto Comment sin guardarlo aún
            new_comment = form.save(commit=False)
            new_comment.article = article  # asocia el comentario al artículo
            new_comment.save()
            return redirect('article_detail', pk=article.pk)
    else:
        form = CommentForm()

    return render(request, 'blog/article_detail.html', {
        'article': article,
        'comments': comments,
        'form': form
    })