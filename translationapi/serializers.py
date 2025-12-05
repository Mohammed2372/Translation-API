from rest_framework import serializers
from rest_framework.serializers import Serializer

from .languages import LANGUAGES


class TranslationSerializer(Serializer):
    text = serializers.CharField(
        max_length=500,
        style={"base_template": "textarea.html", "rows": 3},
        help_text="Enter text to translate",
    )
    source = serializers.ChoiceField(choices=LANGUAGES, help_text="Original Language")
    target = serializers.ChoiceField(choices=LANGUAGES, help_text="Target Language")

    class Meta:
        fields = ["text", "source", "target"]


class StatusSerializer(Serializer):
    status = serializers.CharField(help_text="pending, processing, completed or error")
    result = serializers.JSONField(
        required=False, help_text="the translation result (if completed)"
    )
    message = serializers.CharField(required=False)
