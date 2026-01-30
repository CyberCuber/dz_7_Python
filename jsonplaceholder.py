import requests
import json

def fetch_and_display_posts(limit=5):
    """
    Получает и отображает посты с JSONPlaceholder API.
    
    Args:
        limit (int): Количество постов для отображения (по умолчанию 5)
    """
    # Настройки API
    API_ENDPOINT = "https://jsonplaceholder.typicode.com"
    RESOURCE = "/posts"
    
    print(f"Запрос к API: {API_ENDPOINT}{RESOURCE}")
    print("=" * 60)
    
    try:
        # Выполнение HTTP GET запроса
        api_response = requests.get(f"{API_ENDPOINT}{RESOURCE}", timeout=10)
        
        # Проверка успешности запроса
        if api_response.status_code != 200:
            print(f"Ошибка API: Код {api_response.status_code}")
            return None
        
        # Парсинг JSON ответа
        try:
            all_posts = api_response.json()
        except json.JSONDecodeError:
            print("Ошибка: Некорректный JSON-ответ от сервера")
            return None
        
        # Проверка структуры данных
        if not isinstance(all_posts, list):
            print(f"Ошибка: Ожидался список, получен {type(all_posts)}")
            return None
        
        if not all_posts:
            print("Нет доступных постов для отображения")
            return None
        
        # Определение количества постов для вывода
        display_count = min(limit, len(all_posts))
        
        print(f"Найдено постов: {len(all_posts)}")
        print(f"Будет показано: {display_count}")
        print("-" * 60)
        
        # Вывод постов
        for index, post in enumerate(all_posts[:display_count], 1):
            print(f"📝 ПОСТ #{index}")
            print(f"   ID: {post.get('id', 'N/A')}")
            print(f"   ЗАГОЛОВОК: {post.get('title', 'Без заголовка')}")
            print(f"   СОДЕРЖАНИЕ: {post.get('body', 'Без содержания')}")
            
            # Дополнительные метаданные (если есть)
            user_id = post.get('userId')
            if user_id:
                print(f"   Автор (ID пользователя): {user_id}")
            
            print("-" * 40)
        
        print(f"✅ Успешно показано {display_count} постов")
        return all_posts[:display_count]
        
    except requests.exceptions.Timeout:
        print("Ошибка: Превышено время ожидания ответа от сервера")
    except requests.exceptions.ConnectionError:
        print("Ошибка: Проблема с подключением к сети")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
    
    return None

def main():
    """Основная функция программы"""
    print("🌐 ПРОГРАММА ДЛЯ РАБОТЫ С JSONPlaceholder API")
    print("=" * 60)
    
    # Запрашиваем количество постов у пользователя
    try:
        user_limit = input("Сколько постов показать? (по умолчанию 5): ").strip()
        limit = int(user_limit) if user_limit.isdigit() and int(user_limit) > 0 else 5
    except ValueError:
        print("Используется значение по умолчанию: 5 постов")
        limit = 5
    
    # Получаем и показываем посты
    posts = fetch_and_display_posts(limit)
    
    # Дополнительная статистика
    if posts:
        print("\n📊 СТАТИСТИКА:")
        print(f"   Всего символов в заголовках: {sum(len(p.get('title', '')) for p in posts)}")
        print(f"   Всего символов в содержании: {sum(len(p.get('body', '')) for p in posts)}")
        avg_title_len = sum(len(p.get('title', '')) for p in posts) / len(posts)
        print(f"   Средняя длина заголовка: {avg_title_len:.1f} символов")

if __name__ == "__main__":
    main()