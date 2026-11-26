from django.shortcuts import render

games = [
]

def welcome(request):
    game_count = len(games)  # Replace this with your actual game count logic
    return render(request, 'welcome.html', {'game_count': game_count, 'games': games})
