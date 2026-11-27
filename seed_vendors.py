import django, os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'campus_lost_found.settings')
django.setup()
from finder.models import CampusVendor

vendors = [
    {'name': 'Campus Canteen', 'location': 'Block A, Ground Floor', 'description': 'Hot meals, snacks and beverages for students', 'logo_emoji': '🍽️', 'max_discount_coins': 50},
    {'name': 'The Book Nook', 'location': 'Library Block, 1st Floor', 'description': 'Stationery, notebooks and study supplies', 'logo_emoji': '📚', 'max_discount_coins': 30},
    {'name': 'Brew Corner', 'location': 'Student Union, Ground Floor', 'description': 'Coffee, tea and cold drinks', 'logo_emoji': '☕', 'max_discount_coins': 25},
]

for v in vendors:
    obj, created = CampusVendor.objects.get_or_create(name=v['name'], defaults=v)
    status = 'Created' if created else 'Already exists'
    print(status + ': ' + obj.name)

print('Done.')
