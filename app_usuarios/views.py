from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario
import bcrypt
from django.utils import timezone

# Listar usuarios
def index(request):
    usuarios = Usuario.objects.all()
    return render(request, 'listar_usuarios.html', {'usuarios': usuarios})

# Ver usuario (opcional, puedes usarlo si quieres detalle)
def ver_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    return render(request, 'ver_usuario.html', {'usuario': usuario}) # Asegúrate de crear ver_usuario.html si quieres usarlo

# Agregar usuario
def agregar_usuario(request):
    if request.method == 'POST':
        nombre = request.POST['nombre']
        apellido = request.POST['apellido']
        email = request.POST['email']
        password = request.POST['password']

        # Encriptar la contraseña
        hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        Usuario.objects.create(
            nombre=nombre,
            apellido=apellido,
            email=email,
            password_hash=hashed_password,
            fecha_registro=timezone.now()
        )
        return redirect('inicio')
    return render(request, 'agregar_usuario.html')

# Editar usuario
def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    if request.method == 'POST':
        usuario.nombre = request.POST['nombre']
        usuario.apellido = request.POST['apellido']
        usuario.email = request.POST['email']

        new_password = request.POST.get('password')
        if new_password:
            usuario.password_hash = bcrypt.hashpw(new_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

        usuario.save()
        return redirect('inicio')
    return render(request, 'editar_usuario.html', {'usuario': usuario})

# Borrar usuario
def borrar_usuario(request, id):
    usuario = get_object_or_404(Usuario, id=id)
    if request.method == 'POST':
        usuario.delete()
        return redirect('inicio')
    return render(request, 'borrar_usuario.html', {'usuario': usuario})