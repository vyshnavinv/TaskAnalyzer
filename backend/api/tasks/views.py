from django.http import JsonResponse

def analyze_tasks(request):
    return JsonResponse({"message": "API working!"})
