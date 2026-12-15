from django.conf import settings
from django.core.files import File
from django.db import migrations


def load_products(apps, schema_editor):
    Product = apps.get_model('store', 'Product')
    products = [
        ('watch', 'ساعت هوشمند S8', 'بند سیلیکونی سبز و نمایشگر رنگی', 2680000),
        ('speaker', 'اسپیکر بلوتوثی Mini', 'اسپیکر جمع‌وجور با بدنه پارچه‌ای نارنجی', 1250000),
        ('earbuds', 'هندزفری بی‌سیم Air', 'دو گوشی سبک با محفظه شارژ سفید', 1490000),
    ]
    for slug, name, description, price in products:
        filename = slug + '.jpg'
        if not Product.objects.filter(name=name).exists():
            with (settings.BASE_DIR / 'demo' / filename).open('rb') as image:
                Product.objects.create(name=name, description=description, price=price,
                                       stock=8, image=File(image, name=filename))


class Migration(migrations.Migration):
    dependencies = [('store', '0004_demo_product')]
    operations = [migrations.RunPython(load_products, migrations.RunPython.noop)]
