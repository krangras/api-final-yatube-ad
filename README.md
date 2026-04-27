<<<<<<< HEAD
# API для Yatube

Социальная сеть для публикации постов, комментариев и подписок.

## Описание

API для платформы Yatube, которая позволяет пользователям:
- Публиковать посты с текстом и изображениями
- Оставлять комментарии к постам
- Подписываться на других авторов
- Просматривать посты в группах

Проект представляет собой бэкенд-часть приложения с REST API интерфейсом.

## Технологии

- Python 3.10+
- Django 3.2
- Django REST Framework 3.14
- Djoser (аутентификация)
- SQLite3 (разработка)

## Установка и запуск

### 1. Клонируйте репозиторий

```bash
git clone <url-вашего-репозитория>
cd api-final-yatube-ad
```

### 2. Создайте виртуальное окружение

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Установите зависимости

```bash
pip install -r requirements.txt
```

### 4. Выполните миграции

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Создайте суперпользователя (опционально)

```bash
python manage.py createsuperuser
```

### 6. Запустите сервер

```bash
python manage.py runserver
```

Сервер будет доступен по адресу: `http://127.0.0.1:8000/`

## Документация API

После запуска сервера документация доступна по адресу:
- `http://127.0.0.1:8000/redoc/` - в формате Redoc

## Примеры запросов к API

### Получение списка всех постов
```http
GET /api/v1/posts/
```

Ответ:
```json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "text": "Первый пост!",
      "pub_date": "2024-01-15T10:00:00Z",
      "author": "username",
      "group": null,
      "image": null
    }
  ]
}
```

### Создание нового поста (требуется авторизация)
```http
POST /api/v1/posts/
Authorization: Token <ваш_токен>
Content-Type: application/json

{
  "text": "Мой новый пост",
  "group": 1
}
```

### Получение комментариев к посту
```http
GET /api/v1/posts/1/comments/
```

### Добавление комментария
```http
POST /api/v1/posts/1/comments/
Authorization: Token <ваш_токен>
Content-Type: application/json

{
  "text": "Отличный пост!"
}
```

### Подписка на автора
```http
POST /api/v1/follow/
Authorization: Token <ваш_токен>
Content-Type: application/json

{
  "following": "author_username"
}
```

### Получение списка подписок
```http
GET /api/v1/follow/
Authorization: Token <ваш_токен>
```

### Поиск подписок по имени пользователя
```http
GET /api/v1/follow/?search=username
Authorization: Token <ваш_токен>
```

### Получение токена авторизации
```http
POST /api/v1/auth/token/login/
Content-Type: application/json

{
  "username": "your_username",
  "password": "your_password"
}
```

Ответ:
```json
{
  "auth_token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"
}
```

## Эндпоинты API

| Метод | Эндпоинт | Описание | Доступ |
|-------|----------|----------|--------|
| GET | `/api/v1/posts/` | Получить список постов | Все |
| POST | `/api/v1/posts/` | Создать пост | Аутентифицированные |
| GET | `/api/v1/posts/{id}/` | Получить пост по ID | Все |
| PUT/PATCH | `/api/v1/posts/{id}/` | Изменить пост | Автор |
| DELETE | `/api/v1/posts/{id}/` | Удалить пост | Автор |
| GET | `/api/v1/groups/` | Получить список групп | Все |
| GET | `/api/v1/groups/{id}/` | Получить группу по ID | Все |
| GET | `/api/v1/posts/{post_id}/comments/` | Получить комментарии | Все |
| POST | `/api/v1/posts/{post_id}/comments/` | Добавить комментарий | Аутентифицированные |
| GET | `/api/v1/follow/` | Получить подписки | Аутентифицированные |
| POST | `/api/v1/follow/` | Подписаться | Аутентифицированные |

## Права доступа

- **Неаутентифицированные пользователи**: только чтение (GET)
- **Аутентифицированные пользователи**: 
  - Создание постов и комментариев
  - Редактирование/удаление своего контента
  - Подписки на авторов
- **Авторы**: полный контроль над своими постами и комментариями

## Ошибки и их обработка

- `400 Bad Request` - неверные данные в запросе
- `401 Unauthorized` - требуется аутентификация
- `403 Forbidden` - недостаточно прав
- `404 Not Found` - ресурс не найден

Пример ошибки при подписке на себя:
```json
{
  "following": ["Нельзя подписаться на самого себя"]
}
```

## Тестирование

Для тестирования API используйте коллекцию Postman, которая находится в директории `postman_collection/` проекта.

## Лицензия

MIT

## Автор

krangras
=======
# api_final
api final
>>>>>>> 499d9925ef9bef4addaa9e263a8dd1320fcf7d15
