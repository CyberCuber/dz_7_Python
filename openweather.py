import requests
import json
import os
from datetime import datetime

class WeatherApp:
    """Класс для работы с OpenWeather API"""
    
    def __init__(self, api_key=None):
        """
        Инициализация приложения погоды.
        
        Args:
            api_key (str): API ключ OpenWeather. Если None, будет запрошен у пользователя.
        """
        self.api_key = api_key or self._get_api_key()
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        
    def _get_api_key(self):
        """Получение API ключа от пользователя"""
        key = input("Введите ваш OpenWeather API ключ: ").strip()
        if not key:
            print("⚠API ключ не может быть пустым!")
            return self._get_api_key()
        return key
    
    def _convert_timestamp(self, timestamp):
        """Конвертация timestamp в читаемое время"""
        if not timestamp:
            return "Нет данных"
        return datetime.fromtimestamp(timestamp).strftime('%H:%M:%S')
    
    def get_weather_data(self, location):
        """
        Получение данных о погоде для указанного местоположения.
        
        Args:
            location (str): Название города (можно с указанием страны)
            
        Returns:
            dict: Данные о погоде или None при ошибке
        """
        # Параметры запроса
        params = {
            'q': location,
            'appid': self.api_key,
            'units': 'metric',  # Градусы Цельсия
            'lang': 'ru'        # Русский язык
        }
        
        print(f"\nПоиск погоды для: {location}")
        
        try:
            # Выполнение запроса
            response = requests.get(self.base_url, params=params, timeout=15)
            
            # Обработка HTTP ошибок
            if response.status_code == 401:
                print("Ошибка авторизации. Проверьте API ключ.")
                return None
            elif response.status_code == 404:
                print("Город не найден. Попробуйте уточнить запрос (например: 'Москва,ru').")
                return None
            elif response.status_code != 200:
                print(f"Ошибка API: Код {response.status_code}")
                return None
            
            # Парсинг JSON
            try:
                weather_info = response.json()
            except json.JSONDecodeError:
                print("Некорректный ответ от сервера")
                return None
            
            return weather_info
            
        except requests.exceptions.Timeout:
            print("Превышено время ожидания ответа")
        except requests.exceptions.ConnectionError:
            print("Ошибка подключения к интернету")
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")
        
        return None
    
    def display_weather(self, weather_data):
        """Красивый вывод данных о погоде"""
        if not weather_data:
            return
        
        print("\n" + "="*50)
        print(f"ПОГОДА В {weather_data.get('name', 'Неизвестно').upper()}")
        print("="*50)
        
        # Основные данные
        main_info = weather_data.get('main', {})
        weather_desc = weather_data.get('weather', [{}])[0]
        
        print(f"Местоположение: {weather_data.get('name', 'N/A')}, {weather_data.get('sys', {}).get('country', 'N/A')}")
        print(f"Температура: {main_info.get('temp', 'N/A')}°C")
        print(f"Ощущается как: {main_info.get('feels_like', 'N/A')}°C")
        print(f"Описание: {weather_desc.get('description', 'N/A').capitalize()}")
        print(f"Влажность: {main_info.get('humidity', 'N/A')}%")
        print(f"Давление: {main_info.get('pressure', 'N/A')} гПа")
        
        # Ветер
        wind_info = weather_data.get('wind', {})
        if wind_info:
            print(f"Ветер: {wind_info.get('speed', 'N/A')} м/с")
            if 'deg' in wind_info:
                directions = ['С', 'СВ', 'В', 'ЮВ', 'Ю', 'ЮЗ', 'З', 'СЗ']
                idx = round(wind_info['deg'] / 45) % 8
                print(f"   Направление: {wind_info['deg']}° ({directions[idx]})")
        
        # Облачность
        clouds_info = weather_data.get('clouds', {})
        if 'all' in clouds_info:
            print(f"Облачность: {clouds_info['all']}%")
        
        # Видимость
        visibility = weather_data.get('visibility')
        if visibility:
            visibility_km = visibility / 1000
            print(f"Видимость: {visibility_km:.1f} км")
        
        # Восход и закат
        sys_info = weather_data.get('sys', {})
        if 'sunrise' in sys_info and 'sunset' in sys_info:
            print(f"Восход: {self._convert_timestamp(sys_info['sunrise'])}")
            print(f"Закат: {self._convert_timestamp(sys_info['sunset'])}")
        
        # Координаты
        coord_info = weather_data.get('coord', {})
        if coord_info:
            print(f"Координаты: {coord_info.get('lat', 'N/A')}°N, {coord_info.get('lon', 'N/A')}°E")
        
        print("="*50)
    
    def run(self):
        """Запуск основного цикла приложения"""
        print("="*60)
        print("ПРИЛОЖЕНИЕ ПОГОДЫ v1.0")
        print("="*60)
        
        while True:
            print("\nВыберите действие:")
            print("1. Узнать погоду")
            print("2. Сменить API ключ")
            print("3. Выход")
            
            choice = input("\nВаш выбор (1-3): ").strip()
            
            if choice == '1':
                city = input("\nВведите название города: ").strip()
                if city:
                    weather_data = self.get_weather_data(city)
                    if weather_data:
                        self.display_weather(weather_data)
                else:
                    print("Название города не может быть пустым!")
            
            elif choice == '2':
                self.api_key = self._get_api_key()
                print("API ключ обновлен")
            
            elif choice == '3':
                print("\nДо свидания!")
                break
            
            else:
                print("Неверный выбор. Попробуйте снова.")

def main():
    """Точка входа в программу"""
    # Проверка наличия API ключа в переменных окружения
    api_key = os.environ.get('OPENWEATHER_API_KEY')
    
    # Создание и запуск приложения
    app = WeatherApp(api_key)
    app.run()

if __name__ == "__main__":
    main()