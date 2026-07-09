from django.contrib.auth.decorators import login_required
from django.contrib.contenttypes.models import ContentType
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import LikedItem


@login_required
def toggle_like(request, app_label, model_name, object_id):
    content_type = get_object_or_404(ContentType, app_label=app_label, model=model_name.lower())
    model_class = content_type.model_class()
    obj = get_object_or_404(model_class, pk=object_id)

    like, created = LikedItem.objects.get_or_create(
        user=request.user,
        content_type=content_type,
        object_id=obj.pk,
    )

    if not created:
        like.delete()
        action = 'removed'
    else:
        action = 'added'

    count = LikedItem.objects.filter(content_type=content_type, object_id=obj.pk).count()
    return JsonResponse({'status': 'ok', 'action': action, 'like_count': count})


def like_count(request, app_label, model_name, object_id):
    content_type = get_object_or_404(ContentType, app_label=app_label, model=model_name.lower())
    count = LikedItem.objects.filter(content_type=content_type, object_id=object_id).count()
    return JsonResponse({'like_count': count})
