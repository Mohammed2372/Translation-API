from rest_framework import serializers
from rest_framework.serializers import ModelSerializer

from .languages import LANGUAGES


class TranslationSerializer(ModelSerializer):
    text = serializers.CharField(
        max_length=500,
        style={"base_template": "textarea.html", "rows": 3},
        help_text="Enter text to translate",
    )
    source = serializers.ChoiceField(choices=LANGUAGES, help_text="Original Language")
    target = serializers.ChoiceField(choices=LANGUAGES, help_text="Target Language")

    class Meta:
        fields = ["text", "source", "target"]
        model = None