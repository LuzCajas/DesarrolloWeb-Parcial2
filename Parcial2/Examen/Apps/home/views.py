from django.shortcuts import render
from django.views.generic import TemplateView
from django.urls import reverse_lazy
from .models import Usuario, Video
from .forms import UsuarioForm, VideoForm

# Create your views here.
class HomeView(TemplateView):
    template_name = 'home.html'

def ListarUsuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'usuarios.html', {'usuarios': usuarios})

def ListarVideos(request):
    videos = Video.objects.all()
    return render(request, 'videos.html', {'videos': videos})

class CrearUsuario(TemplateView):
    template_name = 'crear_usuario.html'
    form_class = UsuarioForm
    success_url = reverse_lazy('home:usuariosapp')

class CrearVideo(TemplateView):
    template_name = 'crear_video.html'
    form_class = VideoForm
    success_url = reverse_lazy('home:videosapp')