from django.shortcuts import render
from config.views import games
# Create your views here.
def welcome(request):
    game_count = len(games)
    return render(request, 'welcome.html', {'game_count': game_count, 'games': games})