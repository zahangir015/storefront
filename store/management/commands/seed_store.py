import random
from datetime import date, timedelta

from django.core.management.base import BaseCommand
from django.utils.text import slugify
from faker import Faker

from store.models import Collection, Product, Customer, Order, OrderItem


def generate_sku(product_title: str) -> str:
    clean = ''.join(ch for ch in product_title.title() if ch.isalnum())
    return f"SKU-{clean[:10]}-{random.randint(1000, 9999)}"


def build_unique_slug(title: str) -> str:
    base_slug = slugify(title)[:50]
    slug = base_slug
    counter = 1
    while Product.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    return slug


def generate_order_status() -> str:
    return random.choice([Order.STATUS_PENDING, Order.STATUS_SHIPPED, Order.STATUS_DELIVERED])


def generate_payment_status() -> bool:
    return random.choice([True, False])


def generate_total_amount(items):
    return sum(item['quantity'] * item['unit_price'] for item in items)


class Command(BaseCommand):
    help = 'Seed collections, products, customers, orders, and order items.'

    def add_arguments(self, parser):
        parser.add_argument('--collections', type=int, default=5, help='Number of collections to create')
        parser.add_argument('--products', type=int, default=50, help='Number of products to create')
        parser.add_argument('--customers', type=int, default=50, help='Number of customers to create')
        parser.add_argument('--skip-customers', action='store_true', help='Use existing customers and do not create new ones')
        parser.add_argument('--orders', type=int, default=100, help='Number of orders to create')
        parser.add_argument('--order-items', type=int, default=300, help='Number of order items to create')

    def handle(self, *args, **options):
        faker = Faker()
        Faker.seed(1234)
        random.seed(1234)

        collections = []
        for _ in range(options['collections']):
            collection = Collection.objects.create(title=faker.word().title())
            collections.append(collection)

        products = []
        for _ in range(options['products']):
            title = faker.unique.word().title()
            product = Product.objects.create(
                title=title,
                slug=build_unique_slug(title),
                description=faker.text(max_nb_chars=200),
                unit_price=round(random.uniform(5.0, 500.0), 2),
                inventory=random.randint(10, 200),
                collection=random.choice(collections),
            )
            products.append(product)

        if options['skip_customers']:
            customers = list(Customer.objects.all())
            if not customers:
                self.stdout.write(self.style.WARNING(
                    'No existing customers found; creating new customers instead.'
                ))
            else:
                self.stdout.write(self.style.SUCCESS(
                    f'Using {len(customers)} existing customers.'
                ))

        if not options['skip_customers'] or not customers:
            customers = []
            for _ in range(options['customers']):
                customer = Customer.objects.create(
                    first_name=faker.first_name(),
                    last_name=faker.last_name(),
                    email=faker.unique.email(),
                    phone_number=''.join(ch for ch in faker.phone_number() if ch.isdigit())[:20],
                    birth_date=faker.date_between(start_date=date.today() - timedelta(days=365 * 70), end_date=date.today() - timedelta(days=365 * 18)),
                    membership=random.choice([Customer.MEMBERSHIP_BRONZE, Customer.MEMBERSHIP_SILVER, Customer.MEMBERSHIP_GOLD]),
                )
                customers.append(customer)

        if not customers:
            raise RuntimeError('No customers available for order generation.')

        orders = []
        for _ in range(options['orders']):
            customer = random.choice(customers)
            status = generate_order_status()
            payment_status = generate_payment_status()
            order = Order.objects.create(
                customer=customer,
                status=status,
                payment_status=payment_status,
                total_amount=0,
            )
            orders.append(order)

        order_items_count = options['order_items']
        for _ in range(order_items_count):
            order = random.choice(orders)
            product = random.choice(products)
            quantity = random.randint(1, 5)
            unit_price = float(product.unit_price)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=quantity,
                unit_price=unit_price,
            )

        # Update order totals after creating order items
        for order in orders:
            total = sum(item.quantity * item.unit_price for item in order.items.all())
            order.total_amount = round(total, 2)
            order.save()

        self.stdout.write(self.style.SUCCESS('Seeded collections, products, customers, orders, and order items.'))
