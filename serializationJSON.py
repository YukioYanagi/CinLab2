import json
import datetime
from typing import Any, Dict, List

class BasicJSONSerializer:
    @staticmethod
    def serialize_to_json(data: Any, indent: int = 2) -> str:
        try:
            return json.dumps(data, indent=indent, ensure_ascii=False)
        except TypeError as e:
            raise ValueError(f"Ошибка сериализации: {e}")
    
    @staticmethod
    def deserialize_from_json(json_str: str) -> Any:
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            raise ValueError(f"Ошибка десериализации: {e}")
    
    @staticmethod
    def save_to_file(data: Any, filename: str, indent: int = 2):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=indent, ensure_ascii=False)
            print(f"Данные успешно сохранены в файл: {filename}")
        except Exception as e:
            raise IOError(f"Ошибка сохранения файла: {e}")
    
    @staticmethod
    def load_from_file(filename: str) -> Any:
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            raise FileNotFoundError(f"Файл не найден: {filename}")
        except Exception as e:
            raise IOError(f"Ошибка загрузки файла: {e}")

def demonstrate_basic_serialization():
    """Демонстрирует базовую сериализацию."""
    serializer = BasicJSONSerializer()
    
    sample_data = [
        {
            "name": "Анна",
            "age": 25,
            "city": "Москва",
            "hobbies": ["чтение", "путешествия", "йога"],
            "is_student": False
        },
        {
            "name": "Петр", 
            "age": 30,
            "city": "Санкт-Петербург",
            "hobbies": ["программирование", "гитара"],
            "is_student": True
        }
    ]
    
    print("\n1. Сериализация в строку:")
    json_string = serializer.serialize_to_json(sample_data)
    print(json_string)
    
    print("\n2. Десериализация из строки:")
    python_obj = serializer.deserialize_from_json(json_string)
    print(f"Тип: {type(python_obj)}")
    print(f"Данные: {python_obj}")
    
    print("\n3. Работа с файлами:")
    filename = "data.json"
    serializer.save_to_file(sample_data, filename)
    
    loaded_data = serializer.load_from_file(filename)
    print(f"Загруженные данные: {loaded_data}")

if __name__ == "__main__":
    demonstrate_basic_serialization()