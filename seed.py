
import os
import sys
import django
import urllib.request
import random
from io import BytesIO

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ad_project.settings')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
django.setup()

from django.contrib.auth.models import User
from django.core.files.base import ContentFile
from core_app.models import Category, City, Ad, Banner

# ── Картинки через picsum.photos (работает без ключей) ──────────────────────
def fetch_image(width, height, seed):
    url = f"https://picsum.photos/seed/{seed}/{width}/{height}"
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            return ContentFile(r.read())
    except Exception as e:
        print(f"  ⚠ Не удалось загрузить картинку ({url}): {e}")
        return None

# ── Очистка старых данных ────────────────────────────────────────────────────
print("🧹 Очищаю старые данные...")
Ad.objects.all().delete()
Banner.objects.all().delete()
Category.objects.all().delete()
City.objects.all().delete()
User.objects.filter(is_superuser=False).delete()

# ── Города ──────────────────────────────────────────────────────────────────
print("🏙  Создаю города...")
cities = []
for name in ["Алматы", "Астана", "Шымкент", "Атырау"]:
    cities.append(City.objects.create(name=name))

# ── Категории ────────────────────────────────────────────────────────────────
print("📂 Создаю категории...")
cat_data = [
    ("Электроника",   "electronics"),
    ("Авто",          "cars"),
    ("Недвижимость",  "realty"),
    ("Одежда",        "clothes"),
    ("Спорт",         "sport"),
    ("Для дома",      "home"),
]
categories = []
for i, (name, slug) in enumerate(cat_data):
    cat = Category(name=name, slug=slug)
    img = fetch_image(400, 300, f"cat{i}")
    if img:
        cat.image.save(f"cat_{slug}.jpg", img, save=False)
    cat.save()
    categories.append(cat)
    print(f"  ✓ {name}")

# ── Пользователи ─────────────────────────────────────────────────────────────
print("👤 Создаю пользователей...")
user1 = User.objects.create_user(
    username="aibek",
    password="test1234",
    email="aibek@example.com",
    first_name="Айбек",
    last_name="Сейткали",
)
user2 = User.objects.create_user(
    username="dana",
    password="test1234",
    email="dana@example.com",
    first_name="Дана",
    last_name="Нурова",
)
print("  ✓ aibek / test1234")
print("  ✓ dana  / test1234")

# ── Объявления ───────────────────────────────────────────────────────────────
print("📌 Создаю объявления...")

ads_data = [
    # (автор, категория_idx, title, desc, price, city_idx, is_top)
    (user1, 0, "iPhone 14 Pro 256GB", "Состояние идеальное, куплен в прошлом году. Комплект полный: коробка, кабель, адаптер. Царапин нет.", 280000, 0, True),
    (user1, 0, "MacBook Air M2", "Ноутбук 2023 года, 8GB RAM, 256GB SSD. Работает тихо, батарея держит 10+ часов.", 450000, 0, True),
    (user2, 1, "Toyota Camry 2020", "Продаю семейный автомобиль. Пробег 45 000 км, один хозяин, сервисная книжка в наличии.", 9500000, 0, False),
    (user2, 0, "Samsung Galaxy S23", "Телефон в отличном состоянии. Все функции работают. Чехол и защитное стекло в подарок.", 150000, 1, False),
    (user1, 2, "2-комн. квартира в центре", "Сдаю квартиру на длительный срок. Мебель и техника есть, свежий ремонт, тихий двор.", 180000, 0, True),
    (user2, 3, "Зимняя куртка Canada Goose", "Оригинал, размер M. Носила один сезон. Тёплая, лёгкая, состояние 9/10.", 95000, 1, False),
    (user1, 4, "Велосипед Trek Marlin 5", "Горный байк, 2022 год. Ездил мало, стоит в гараже. Всё в рабочем состоянии.", 120000, 2, False),
    (user2, 5, "Диван угловой", "Угловой диван 2.4м × 1.6м, серый, раскладной. Самовывоз.", 85000, 0, False),
    (user1, 0, "PlayStation 5 + 2 джойстика", "Полный комплект + 5 игр на дисках. Причина продажи — мало времени играть.", 210000, 1, False),
    (user2, 4, "Гантели 20 кг пара", "Разборные гантели, хром. Использовались несколько раз, как новые.", 0, 3, False),
    (user1, 3, "Кроссовки Nike Air Max", "Размер 42, одевал 2 раза. Не подошёл размер. Оригинал, есть чек.", 45000, 0, False),
    (user2, 5, "Холодильник LG двухкамерный", "Рабочий, увезу сам или поможем с доставкой. Высота 185 см.", 65000, 2, False),
]

for i, (author, cat_idx, title, desc, price, city_idx, is_top) in enumerate(ads_data):
    ad = Ad(
        author=author,
        category=categories[cat_idx],
        city=cities[city_idx],
        title=title,
        description=desc,
        price=price,
        is_moderated=True,
        is_top=is_top,
    )
    img = fetch_image(600, 400, f"ad{i+10}")
    if img:
        ad.image.save(f"ad_{i}.jpg", img, save=False)
    ad.save()
    print(f"  ✓ {title}")

print("\n✅ Готово!")
print("=" * 40)
print("Сайт: http://127.0.0.1:8000")
print("Логин 1: aibek / test1234")
print("Логин 2: dana  / test1234")
print("Админка: http://127.0.0.1:8000/admin")
