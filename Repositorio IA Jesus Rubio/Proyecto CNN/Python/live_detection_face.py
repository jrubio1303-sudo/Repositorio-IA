import cv2
import numpy as np
import tensorflow as tf
import json

# -----------------------------
# 1. CARGAR MODELO
# -----------------------------
#modelo 2 my_model.keras
model = tf.keras.models.load_model("modelo_mobilenet_rostros.h5")
#model = tf.keras.models.load_model("modelo_mobilenet_rostros_augmented.h5")

with open("clases.json", "r") as f:
    class_dict = json.load(f)

classes = {v: k for k, v in class_dict.items()}

# -----------------------------
# 2. CARGAR DETECTOR DE CARAS
# -----------------------------
face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + 
                                      "haarcascade_frontalface_default.xml")

# -----------------------------
# 3. INICIAR CÁMARA
# -----------------------------
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detectar rostros
    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    if len(faces) == 0:
        cv2.putText(frame, "Sin rostro detectado", (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    else:
        for (x, y, w, h) in faces:
            # Dibujar recuadro
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

            # Recorte del rostro detectado
            face_img = frame[y:y+h, x:x+w]

            # Preprocesamiento (MISMO tamaño que en training)
            face_imgq = cv2.resize(face_img, (160, 160))
            face_img = face_img / 255.0
            face_img = np.expand_dims(face_img, axis=0)

            # Predicción
            pred = model.predict(face_img)
            idx = np.argmax(pred)
            label = classes[idx]
            confidence = pred[0][idx]

            # Si la confianza es baja, no mostrar nada
            if confidence < 0.80:
                label = "Desconocido"

            # Mostrar etiqueta
            cv2.putText(frame, label, (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.imshow("Reconocimiento Facial", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
