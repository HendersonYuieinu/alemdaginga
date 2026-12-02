from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import Postagem, Evento
from django.views.decorators.cache import cache_page
from django.contrib.admin.views.decorators import staff_member_required
from django.core.files.storage import default_storage
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt


# Create your views here.
@cache_page(60 * 10)
def home_blog(request):
    postagens = Postagem.objects.filter(publicado=True).order_by('-data_criacao')
    contexto = {
        'postagens' : postagens
    }
    return render(request, 'blog/index.html', contexto)

@cache_page(60 * 10)
def eventos_index(request):
    eventos = (
        Evento.objects.filter(publicado=True)
        .exclude(status__iexact="Encerrado")
        .order_by('-data_inicio')
    )
    eventos_encerrados = Evento.objects.filter(
        publicado=True,
        status__iexact="Encerrado"
    ).order_by("data_inicio")
    
    contexto = {
        'eventos' : eventos,
        'eventos_encerrados': eventos_encerrados
    }
    return render(request, 'blog/eventos-index.html', contexto)

@cache_page(60 * 10)
def evento_detalhe(request, slug):
    evento = get_object_or_404(Evento, slug=slug)
    contexto = {
        'evento' : evento
    }
    return render(request, 'blog/template_evento.html', contexto)

@cache_page(60 * 10)
def post_completo(request, slug):
    post = get_object_or_404(Postagem, slug=slug)
    contexto = {
        'post' : post
    }
    
    return render(request, 'blog/template.html', contexto)

def sobre_blog(request):
    return render(request, 'blog/sobre.html' )

def integrantes(request):
    return render(request, 'blog/integrantes.html')

def local_treino(request):
    return render(request, 'blog/treinos.html')

def graduacao(request):
    return render(request, 'blog/graduacao.html')   

def health(request):
    return HttpResponse("Hello world")

@csrf_exempt
@staff_member_required
def upload_image_markdown(request):
    if request.method != "POST":
        return JsonResponse({"sucess": 0,
                             "message": "metodo não permitido"})
        
    arquivo = request.FILES.get("editormd-image-file")
    if not arquivo:
        return JsonResponse({"success": 0, "message": "Nenhuma imagem enviada."})
    
    caminho = default_storage.save(f"mdeditor/{arquivo.name}", arquivo)
    url = default_storage.url(caminho)
    
    return JsonResponse({
        "success": 1,
        "message": "Upload realizado com sucesso!",
        "url": url,
    })