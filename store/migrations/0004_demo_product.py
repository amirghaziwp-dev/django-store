from django.conf import settings
from django.core.files import File
from django.db import migrations


def add_product(apps, schema_editor):
    Product = apps.get_model('store', 'Product')
    name = 'هدفون بی‌سیم مدل N20'
    if Product.objects.filter(name=name).exists():
        return
    with (settings.BASE_DIR / 'demo' / 'headphones.jpg').open('rb') as photo:
        Product.objects.create(
            name=name,
            description='هدفون سرمه‌ای با گوشی‌های نرم و هدبند قابل تنظیم',
            price=1850000,
            stock=12,
            image=File(photo, name='headphones.jpg'),
            is_active=True,
            is_featured=True,
        )


class Migration(migrations.Migration):
    dependencies = [('store', '0003_productimage')]
    operations = [migrations.RunPython(add_product, migrations.RunPython.noop)]
