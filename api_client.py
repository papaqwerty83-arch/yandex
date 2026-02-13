import requests

class YandexDiskClient:
    BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"

    def __init__(self, token):
        self.token = token
        self.headers = {
            "Authorization": f"OAuth {self.token}",
            "Content-Type": "application/json"
        }

    def create_folder(self, path):
        response = requests.put(self.BASE_URL, params={"path": path}, headers=self.headers)
        return response

    def get_resource_info(self, path):
        response = requests.get(self.BASE_URL, params={"path": path}, headers=self.headers)
        return response

    def upload_file_by_url(self, path, url):
        params = {"path": path, "url": url}
        response = requests.post(f"{self.BASE_URL}/upload", params=params, headers=self.headers)
        return response

    def delete_resource(self, path):
        response = requests.delete(self.BASE_URL, params={"path": path}, headers=self.headers)
        return response