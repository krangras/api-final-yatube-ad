<<<<<<< HEAD
from django.contrib.auth import get_user_model
from posts.models import Comment, Follow, Group, Post
from rest_framework import serializers
from rest_framework.relations import SlugRelatedField

User = get_user_model()


class PostSerializer(serializers.ModelSerializer):
    author = SlugRelatedField(slug_field="username", read_only=True)

    class Meta:
        fields = ("id", "text", "pub_date", "author", "group", "image")
        model = Post
        read_only_fields = ("author",)


class GroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = Group
        fields = (
            "id",
            "title",
            "slug",
            "description",
        )
=======
from rest_framework import serializers
from rest_framework.relations import SlugRelatedField


from posts.models import Comment, Post


class PostSerializer(serializers.ModelSerializer):
    author = SlugRelatedField(slug_field='username', read_only=True)

    class Meta:
        fields = '__all__'
        model = Post
>>>>>>> 499d9925ef9bef4addaa9e263a8dd1320fcf7d15


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
<<<<<<< HEAD
        read_only=True, slug_field="username"
    )

    class Meta:
        fields = (
            "id",
            "author",
            "post",
            "text",
            "created",
        )
        model = Comment
        read_only_fields = ("post", "author")


class FollowSerializer(serializers.ModelSerializer):
    user = serializers.SlugRelatedField(
        slug_field="username",
        read_only=True,
        default=serializers.CurrentUserDefault(),
    )
    following = serializers.SlugRelatedField(
        slug_field="username", queryset=User.objects.all()
    )

    class Meta:
        model = Follow
        fields = ("user", "following")
        validators = [
            serializers.UniqueTogetherValidator(
                queryset=Follow.objects.all(),
                fields=("user", "following"),
                message="Вы уже подписаны на этого пользователя",
            )
        ]

    def validate_following(self, value):
        user = self.context.get("request").user
        if user == value:
            raise serializers.ValidationError(
                "Нельзя подписаться на самого себя"
            )
        return value
=======
        read_only=True, slug_field='username'
    )

    class Meta:
        fields = '__all__'
        model = Comment
>>>>>>> 499d9925ef9bef4addaa9e263a8dd1320fcf7d15
