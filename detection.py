import cv2
import numpy as np
import json

class Detect:
    def __init__(self):
        self.model_path = "yolov8n.onnx"
        self.net = cv2.dnn.readNet(self.model_path)  #wczytanie modelu YOLO do OpenCV
        self.net.setPreferableBackend(cv2.dnn.DNN_BACKEND_OPENCV)  #sieć ma korzystać z backendu OpenCV
        self.number_of_people = 0

    def letterbox(self, img, new_shape=(640, 640), color=(114, 114, 114)):
        shape = img.shape[:2]
        ratio = min(new_shape[0] / shape[0], new_shape[1] / shape[1])  #skala do mieszczenia obrazu bez rozciągania
        new_unpad = (int(shape[1] * ratio), int(shape[0] * ratio))  #rozmiar po przeskalowaniu
        dw = new_shape[1] - new_unpad[0]
        dh = new_shape[0] - new_unpad[1]  #marginesy
        dw /= 2
        dh /= 2
        img_resized = cv2.resize(img, new_unpad, interpolation=cv2.INTER_LINEAR)  #skalowanie
        top, bottom = int(round(dh)), int(round(dh))
        left, right = int(round(dw)), int(round(dw))
        img_padded = cv2.copyMakeBorder(img_resized, top, bottom, left, right, cv2.BORDER_CONSTANT, value=color)
        return img_padded, ratio, left, top  #gotowy obraz do modelu

    def detect_people(self, frame):
        input_size = 640
        img_letterboxed, ratio, dw, dh = self.letterbox(frame, new_shape=(input_size, input_size))  #przygotowanie obrazu do modelu
        blob = cv2.dnn.blobFromImage(img_letterboxed, 1/255.0, (input_size, input_size), swapRB=True, crop=False)  #normalizacja pikseli (/255), zmiana kanału BGR na RGB, bez przycinania
        self.net.setInput(blob)
        outputs = self.net.forward()  #predykcja

        H, W, _ = frame.shape
        boxes, confidences = [], []

        #Obsługa różnych kształtów outputu
        if len(outputs.shape) == 3 and outputs.shape[1] == 25200 and outputs.shape[2] == 85:
            output = outputs[0]
        elif len(outputs.shape) == 3 and outputs.shape[1] == 84 and outputs.shape[2] == 8400:
            output = outputs[0].T
        elif len(outputs.shape) == 3 and outputs.shape[1] == 8400 and outputs.shape[2] == 85:
            output = outputs[0]
        else:
            raise ValueError(f"Unexpected output shape: {outputs.shape}")
        
        for detection in output:
            confidence = detection[4]  # YOLOv8: class 0 = person
            if confidence > 0.05:
                cx, cy, w, h = detection[0:4]
                cx *= input_size
                cy *= input_size
                w *= input_size
                h *= input_size  #przeliczanie współrzędnych obrazu na oryginalny rozmiar
                x = int((cx - w / 2 - dw) / ratio)
                y = int((cy - h / 2 - dh) / ratio)
                w = int(w / ratio)
                h = int(h / ratio)
                x = max(0, x)
                y = max(0, y)
                w = min(W - x, w)
                h = min(H - y, h)
                boxes.append([x, y, w, h])
                confidences.append(float(confidence))

        indices = cv2.dnn.NMSBoxes(boxes, confidences, 0.3, 0.4)  #usuwanie nakładających się boxów plus zapis liczby wykrytych ludzi
        self.number_of_people = len(indices) if len(indices) > 0 else 0
        return self.number_of_people

    def process(self, image_path):
        image = cv2.imread(image_path)
        if image is None:
            return json.dumps({'Error': 'Image not found or unable to read.'})
        count = self.detect_people(image)
        return json.dumps({'Sciezka do pliku': image_path, 'Liczba wykrytych ludzi': count})