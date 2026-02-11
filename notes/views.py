from django.shortcuts import render, redirect
from django.http import JsonResponse

from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Note


# ---------------- HOME (optional API-style view)
def home(request):
    data = list(Note.objects.values())
    return JsonResponse(data, safe=False)


# ---------------- SIGNUP
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'notes/signup.html', {'form': form})


# ---------------- LOGIN
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'notes/login.html', {'form': form})


# ---------------- LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------------- DASHBOARD (Protected)
@login_required
def dashboard(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, 'notes/dashboard.html', {'notes': notes})


from .forms import NoteForm

@login_required
def create(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('dashboard')
    else:
        form = NoteForm()

    return render(request, 'notes/create.html', {'form': form})
