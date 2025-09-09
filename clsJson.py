import json
import os

class JsonFile:
    def __init__(self, filename: str):
        self.filename = filename
        if not os.path.exists(filename):
            with open(filename, "w", encoding="utf-8") as f:
                f.write("[]")

    def read(self) -> list:
        with open(self.filename, "r", encoding="utf-8") as f:
            return json.load(f)

    def save(self, data: list):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def find(self, key: str, value):
        data = self.read()
        return [item for item in data if item.get(key) == value]
