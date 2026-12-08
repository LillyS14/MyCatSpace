from rest_framework import serializers

from cats.models import Cat


class CatSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    url = serializers.HyperlinkedIdentityField(view_name="cats:api_detail")

    class Meta:
        model = Cat
        fields = ("id", "name", "description", "birthday", "age", "eyes", "fur", "is_long_haired", "image_url", "url")
