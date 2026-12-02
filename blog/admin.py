from django.contrib import admin
from django import forms
from .models import Postagem,Integrante, Evento
from mdeditor.widgets import MDEditorWidget
# Register your models here.

class PostagemAdminForm(forms.ModelForm):
    class Meta:
        model = Postagem
        fields = "__all__"
        widgets = {
            "conteudo": MDEditorWidget(),
        }

class EventoAdminForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = "__all__"
        widgets = {
            "conteudo": MDEditorWidget(),
        }
        
class PostagemAdmin(admin.ModelAdmin):
    form = PostagemAdminForm
    
class EventoAdmin(admin.ModelAdmin):
    form = EventoAdminForm
    
admin.site.register(Postagem, PostagemAdmin)
admin.site.register(Evento, EventoAdmin)
admin.site.register(Integrante)