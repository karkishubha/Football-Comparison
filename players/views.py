from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Player
def player_list(request):
    players=Player.objects.all
    return render(request,'players/player_list.html',{'players':players})
# Create your views here.
def home(request):
    return render(request, 'players/home.html')

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'players/signup.html', {'form': form})