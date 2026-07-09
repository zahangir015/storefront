from django.shortcuts import render
from django.http import HttpResponse
from django.db.models import Q, F, Value
from django.db.models.aggregates import Count, Max, Min, Avg
from django.core.exceptions import ObjectDoesNotExist
from django.contrib.contenttypes.models import ContentType
from store.models import Product, OrderItem, Order, Customer

# Create your views here.
def say_hello(request):
    try:
        # query_set = Product.objects.all()
        # query_set.filter().filter().order_by()
        # product = Product.objects.get(pk=1)
        # product = Product.objects.filter(pk=1).first()
        # exists = Product.objects.filter(pk=1).exists()
        # query_set = Product.objects.filter(unit_price__gt=20)
        # query_set = Product.objects.filter(unit_price__range=(20, 30))
        # query_set = Product.objects.filter(collection__id__range=(1,2))
        # query_set = Product.objects.filter(title__icontains='save')
        # query_set = Product.objects.filter(created_at__year=2026)
        # query_set = Product.objects.filter(description__isnull=True)
        # query_set = Product.objects.filter(inventory__gt=10, unit_price__lt=20)
        # query_set = Product.objects.filter(inventory__gt=10).filter(unit_price__lt=20)        
        # query_set = Product.objects.filter(Q(inventory__lt=10) | Q(unit_price__lt=20))
        # query_set = Product.objects.filter(Q(inventory__lt=10) | ~Q(unit_price__lt=20))
        # query_set = Product.objects.filter(inventory=F('unit_price'))
        # query_set = Product.objects.order_by('unit_price','-title')
        # query_set = Product.objects.order_by('unit_price')[0]
        # query_set = Product.objects.earliest('unit_price')
        # query_set = Product.objects.all()[5:10]
        # query_set = Product.objects.values('title', 'unit_price', 'collection__title')
        # query_set = Product.objects.filter(id__in=OrderItem.objects.values('product_id').distinct()).order_by('title')
        # query_set = Product.objects.only('id', 'title', 'unit_price')
        # query_set = Order.objects.select_related('customer').prefetch_related('items__product').order_by('-order_date')[:5]
        
        query_set = Customer.objects.annotate(is_new=Value(True))
        result = Product.objects.aggregate(count=Count('id'), min_price=Min('unit_price'), max_price=Max('unit_price'))
        
        contentType = ContentType.objects.get_for_model(Product)
        
        
        
    except ObjectDoesNotExist:
        return HttpResponse("Product not found", status=404)
    
    return render(request, 'hello.html', {'name': 'World', 'orders': list(query_set), 'result' : result})
