from rest_framework import serializers

class NotifySerializer(serializers.Serializer):
    to = serializers.CharField()
    channel = serializers.ChoiceField(choices=['email','sms'])
    subject = serializers.CharField(required=False, allow_blank=True)
    message = serializers.CharField()
    token = serializers.DictField(required=False)
