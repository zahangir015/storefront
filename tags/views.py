from django.contrib.auth.decorators import login_required
from django.contrib.contenttypes.models import ContentType
from django.http import JsonResponse
from django.shortcuts import get_object_or_404

from .models import Tag, TaggedItem


@login_required
def add_tag(request, app_label, model_name, object_id):
    tag_label = request.POST.get('tag')
    if not tag_label:
        return JsonResponse({'status': 'error', 'message': 'Tag label is required.'}, status=400)

    tag, _ = Tag.objects.get_or_create(label=tag_label.strip().lower())
    content_type = get_object_or_404(ContentType, app_label=app_label, model=model_name.lower())
    model_class = content_type.model_class()
    obj = get_object_or_404(model_class, pk=object_id)

    TaggedItem.objects.get_or_create(
        tag=tag,
        content_type=content_type,
        object_id=obj.pk,
    )

    tags = list(obj.tags.values_list('tag__label', flat=True))
    return JsonResponse({'status': 'ok', 'tags': tags})


@login_required
def remove_tag(request, app_label, model_name, object_id):
    tag_label = request.POST.get('tag')
    if not tag_label:
        return JsonResponse({'status': 'error', 'message': 'Tag label is required.'}, status=400)

    content_type = get_object_or_404(ContentType, app_label=app_label, model=model_name.lower())
    model_class = content_type.model_class()
    obj = get_object_or_404(model_class, pk=object_id)

    tag = get_object_or_404(Tag, label=tag_label.strip().lower())
    TaggedItem.objects.filter(tag=tag, content_type=content_type, object_id=obj.pk).delete()

    tags = list(obj.tags.values_list('tag__label', flat=True))
    return JsonResponse({'status': 'ok', 'tags': tags})
