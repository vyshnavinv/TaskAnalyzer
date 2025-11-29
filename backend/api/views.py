from django.http import JsonResponse
import random

def analyze_tasks(request):
    tasks = request.GET.get("tasks", "")
    
    if not tasks:
        return JsonResponse({"error": "No tasks provided!"})

    score = random.randint(1, 100)

    return JsonResponse({
        "message": "Task analysis completed",
        "tasks_received": tasks,
        "score": score
    })

def suggest_tasks(request):
    suggestions = [
        "Complete your pending tasks",
        "Take a short break and refresh",
        "Prioritize tasks with deadlines",
        "Organize tasks into categories"
    ]
    return JsonResponse({
        "message": "Suggestions ready",
        "suggestions": suggestions
    })
