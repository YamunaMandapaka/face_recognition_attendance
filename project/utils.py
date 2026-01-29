import json
from json_minify import json_minify
import os

class Conf:
    def __init__(self, config_file=None):
        # Default values
        self.language = "english-us"
        self.dataset_path = "dataset"
        self.class_code = "PROJECT"
        self.n_face_detection = 30
        self.face_count = 30
        self.db_path = "database/enroll.json"
        self.encodings_path = "output/encodings.pickle"
        self.recognizer_path = "output/recognizer.pickle"
        self.le_path = "output/le.pickle"
        self.detection_method = "hog"

        # Load config file if exists
        if config_file and os.path.exists(config_file):
            with open(config_file, 'r') as f:
                try:
                    data = json.loads(json_minify(f.read()))
                    self.language = data.get("language", self.language)
                    self.dataset_path = data.get("dataset_path", self.dataset_path)
                    self.class_code = data.get("class", self.class_code)
                    self.n_face_detection = data.get("n_face_detection", self.n_face_detection)
                    self.face_count = data.get("face_count", self.face_count)
                    self.db_path = data.get("db_path", self.db_path)
                    self.encodings_path = data.get("encodings_path", self.encodings_path)
                    self.recognizer_path = data.get("recognizer_path", self.recognizer_path)
                    self.le_path = data.get("le_path", self.le_path)
                    self.detection_method = data.get("detection_method", self.detection_method)
                except json.JSONDecodeError:
                    print(f"Warning: Invalid JSON in {config_file}. Using default config.")
