from django.shortcuts import render
from django import template

def home(request):
    # Теперь функция не просто возвращает текст, 
    # а «рисует» HTML-файл из папки templates
    return render(request, 'templates/static_handler.html')
