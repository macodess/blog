from django.shortcuts import render


def sobre_site(request):
    return render(request, 'sobre_site.html')


def sobre_autor(request):
    return render(request, 'sobre_autor.html')


def privacidade(request):
    return render(request, 'privacidade.html')