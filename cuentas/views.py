from django.shortcuts import render, redirect

def inicio(request):
    return redirect('login')
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import RegistroForm

def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistroForm()
    return render(request, "cuentas/registro.html", {"form": form})

@login_required
def panel(request):
    return render(request, "cuentas/panel.html")