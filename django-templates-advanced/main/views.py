from django.shortcuts import render

def task_planner(request):
    tasks = [
        {'title': 'Wake up', 'time': '07:00', 'completed': True, 'category': 'Morning'},
        {'title': 'Coffee Time', 'time': '08:00', 'completed': True, 'category': 'Morning'},
        {'title': 'Write some Python code', 'time': '10:00', 'completed': False, 'category': 'Studying'},
        {'title': 'Dinner Time', 'time': '13:00', 'completed': False, 'category': 'Food'},
        {'title': 'Homework', 'time': '16:00', 'completed': False, 'category': 'Studying'},
    ]
    
    categories = sorted(list(set(task['category'] for task in tasks)))
    

    context = {
        'tasks': tasks,
        'categories': categories,
    }
    
    return render(request, 'main/planner.html', context)
    