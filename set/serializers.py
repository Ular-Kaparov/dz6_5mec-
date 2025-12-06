from rest_framework import serializers
from .models import Comment


class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = "__all__"
        read_only_fields = ("likes", "created_at")

    def validate_message(self, value):
        if not value.strip():
            raise serializers.ValidationError("Поле message не может быть пустым.")
        return value