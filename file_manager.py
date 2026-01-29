import json

class FileManager:
    FILE_NAME = "data.json"

    @staticmethod
    def load_data():
        try:
            with open(FileManager.FILE_NAME, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return {"books": []}

    @staticmethod
    def save_data(data):
        with open(FileManager.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
