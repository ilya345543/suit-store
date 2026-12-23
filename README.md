# SUIT STORE

Учебный интернет-магазин мужских костюмов на Django.

## Быстрый запуск на Windows PowerShell

Откройте PowerShell в папке, где лежат `manage.py` и `requirements.txt`:

```powershell
py -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py manage.py migrate
py manage.py seed_shop
py manage.py createsuperuser
py manage.py runserver
```

Откройте сайт: http://127.0.0.1:8000/

Если команда `py` недоступна, используйте `python` вместо `py`.

## Что создаётся автоматически

При первом запуске `py manage.py migrate` Django создаёт файл `db.sqlite3` и все таблицы. Поэтому база не должна вручную собираться в сторонней программе. Команда `seed_shop` добавляет демонстрационные товары и размеры; её можно пропустить, если база уже заполнена.

## Возможности

- регистрация и вход покупателей;
- каталог костюмов с фотографиями, цветами, размерами и остатками;
- корзина и оформление заказа с адресом и телефоном;
- раздел «Мои заказы»;
- административное управление товарами и заказами;
- четыре статуса заказа: «Оформлен», «Подтверждён», «В доставке», «Доставлен».

## Администратор

Создайте его командой:

```powershell
py manage.py createsuperuser
```

После входа администратору доступны разделы «Каталог» и «Управление». Стандартная панель Django находится по адресу http://127.0.0.1:8000/admin/.

## Примеры запросов к базе через консоль Django

```powershell
py manage.py shell
```

```python
from shop.models import Product, Order, ProductVariant

Product.objects.all()             # все товары
Product.objects.count()            # количество товаров
Order.objects.all()                # все заказы
Order.objects.filter(status="ordered")
ProductVariant.objects.filter(stock__gt=0)
```

Выйти из консоли: `exit()`.

## Переменные окружения

For a persistent local key, set DJANGO_SECRET_KEY in your environment.

## Структура проекта

- `shop/models.py` — модели базы данных;
- `shop/views.py` — серверная логика и обработчики страниц;
- `shop/templates/` — HTML-шаблоны интерфейса;
- `shop/static/` — CSS и изображения;
- `shop/management/commands/seed_shop.py` — заполнение демоданными;
- `store/settings.py` — настройки Django;
- `db.sqlite3` — локальная база, создаваемая миграциями.
