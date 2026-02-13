import os
import pytest
import uuid
from api_client import YandexDiskClient
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISK_TOKEN")

@pytest.fixture
def api():
    return YandexDiskClient(TOKEN)

def test_yandex_disk_operations(api):
    print(f"\nИспользую токен: {TOKEN[:3]}***{TOKEN[-3:]}")
    folder_name = f"test_folder_{uuid.uuid4().hex[:8]}"
    file_path = f"{folder_name}/image.jpg"
    external_file_url = "https://yastatic.net/s3/home/static/main/logo.png"

    # 1. PUT — Создаем папку
    create_res = api.create_folder(folder_name)
    # Выводим подробности ошибки, если она случится
    assert create_res.status_code == 201, f"Ошибка {create_res.status_code}: {create_res.json()}"

    # 2. POST — Загружаем файл
    upload_res = api.upload_file_by_url(file_path, external_file_url)
    assert upload_res.status_code == 202

    # 3. GET — Проверяем инфо
    get_res = api.get_resource_info(folder_name)
    assert get_res.status_code == 200

    # 4. DELETE — Удаляем
    del_res = api.delete_resource(folder_name)
    assert del_res.status_code in [202, 204]