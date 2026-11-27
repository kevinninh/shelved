from django.shortcuts import render

games = [
  {'title':'persona 5', 'status':'playing'},
  {'title':'resident evil', 'status':'completed'}
]
# Create your views here.
def welcome(request):
    game_count = len(games)
    return render(request, 'welcome.html', {'game_count': game_count, 'games': games})