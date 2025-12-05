from rest_framework.views import APIView
from rest_framework.response import Response
from celery.result import AsyncResult
from drf_spectacular.utils import extend_schema


from .tasks import perform_translation
from .serializers import TranslationSerializer, StatusSerializer


# Create your views here.
@extend_schema(
    request=TranslationSerializer,
    responses={200: StatusSerializer},
    description="Submit a text for translation.",
)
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

        try:
            result = task.get(timeout=10)
            return Response(
                {"task id": task.id, "status": "completed", "result": result}
            )
        except TimeoutError:
            return Response(
                {
                    "status": "processing",
                    "task_id": task.id,
                    "message": "Translation is taking longer than usual. Use the /status/task_id endpoint.",
                },
                status=200,
            )


class StatusView(APIView):
    @extend_schema(
        responses=StatusSerializer,
        description="Check the status of a translation task using its ID.",
    )
    def get(self, request, task_id) -> Response:
        task_result = AsyncResult(task_id)

        if task_result.ready():
            result_data = (
                task_result.result
                if isinstance(task_result.result, dict)
                else {"error": str(task_result.result)}
            )
            return Response({"status": "completed", "result": result_data})
        else:
            return Response({"status": "pending", "message": "Still translating..."})
