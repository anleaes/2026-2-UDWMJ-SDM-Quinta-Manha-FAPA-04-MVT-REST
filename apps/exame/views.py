from django.shortcuts import render,redirect, get_object_or_404
from .forms import ExameForm
from .models import Exame

# Create your views here.

def add_exame(request):
    template_name = 'exames/adicionar_exame.html'
    context = {}
    if request.method == "POST":
        form = ExameForm(request.POST)
        if form.is_valid():
            f = form.save(commit=False)
            f.save()
            form.save_m2m()
            return redirect('exames:list_exame')
    form = ExameForm()
    context ['form'] = form
    return render(request, template_name, context)

def list_exame(request):
    template_name = 'exames/lista_exame.html'
    exames = Exame.objects.filter()
    context = {
        'exames' : exames
    }
    return render(request, template_name, context)

def menu_exame(request):
    template_name = 'exames/menu_exame.html'
    context = {}
    return render(request, template_name, context)

def delete_exame(request, id_exame):
    exame = Exame.objects.get(id=id_exame)
    exame.delete()
    return redirect('exames:list_exame')

def edit_exame(request, id_exame):
    template_name = 'exames/adicionar_exame.html'
    context = {}
    exame = get_object_or_404(Exame, id=id_exame)
    if request.method == 'POST':
        form = ExameForm(request.POST, instance = exame)
        if form.is_valid():
            form.save()
            return redirect('exames:list_exame')
    form = ExameForm(instance=exame)
    context ['form'] = form
    return render(request, template_name, context)