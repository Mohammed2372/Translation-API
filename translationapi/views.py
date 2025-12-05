from rest_framework.views import APIView
from rest_framework.response import Response
from celery.result import AsyncResult


from .tasks import perform_translation
from .serializers import TranslationSerializer


# Create your views here.
class TranslateView(APIView):
    serializer_class = TranslationSerializer

    def post(self, request) -> Response:
        serializer = self.serializer_class(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=400)

        text = request.data.get("text")
        source = request.data.get("source")
        target = request.data.get("target")

        if not text:
            return Response({"error": "No text provided"}, status=400)

        # send task to Celery/Redis
        task = perform_translation.delay(
            text, source, target
        )  # .delay() is what makes it asynchronous!

        # return id
        return Response(
            {
                "task_id": task.id,
                "status": "processing",
                "message": "Translation started in background",
            }
        )


class StatusView(APIView):
    def get(self, request, task_id):
        task_result = AsyncResult(task_id)

        if task_result.ready():
            return Response({"status": "completed", "result": task_result.result})
        else:
            return Response({"status": "pending", "message": "Still translating..."})
