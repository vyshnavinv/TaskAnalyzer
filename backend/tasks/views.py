from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .scoring import compute_scores


class AnalyzeTasks(APIView):
    def post(self, request):
        tasks = request.data.get("tasks", [])
        if not isinstance(tasks, list):
            return Response({"error": "Tasks must be a list"}, status=400)

        try:
            scored = compute_scores(tasks)
        except Exception as e:
            return Response({"error": str(e)}, status=400)

        for t in scored:
            t["explanation"] = f"Score calculated using importance={t.get('importance')} and hours={t.get('estimated_hours')}"

        return Response({"tasks": scored})


class SuggestTasks(APIView):
    def get(self, request):
        import json

        raw = request.query_params.get("tasks")
        if not raw:
            return Response({"error": "Please pass ?tasks=<json>"}, status=400)

        tasks = json.loads(raw)
        scored = compute_scores(tasks)
        top3 = scored[:3]

        for t in top3:
            t["explanation"] = f"Selected because of high score {t['score']}"

        return Response({"suggestions": top3})
