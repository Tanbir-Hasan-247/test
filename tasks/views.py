from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def task_list(request):
    return render(request, 'index.html')

def test(request):
    context = {
        'name': 'Tanbir Hasan',
        'age': 25,
        'city': 'Dhaka',
        'hobbies': ['coding', 'traveling', 'cooking'],
    }
    return render(request, 'task.html', context)