import cv2
import numpy as np
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Crear el objeto ImageDataGenerator
train_datagen = ImageDataGenerator(
    rescale=1./255,
    shear_range=0.2,
    zoom_range=0.2,
    horizontal_flip=True
)

# 2. Crear el generador de entrenamiento (train_generator)
# Asegúrate de que 'ruta/a/tu/dataset/train' apunte a tu carpeta de entrenamiento
train_generator = train_datagen.flow_from_directory(
    'D:\jrubi\Documents\TECNOLOGICO\9no Semestre\IA\Celebrity Faces Dataset', # <--- ¡Asegúrate de cambiar esta ruta!
    target_size=(32, 32), # O el tamaño que uses
    batch_size=32,
    class_mode='categorical'
)

# AHORA puedes usar train_generator para obtener las clases:
classes = list(train_generator.class_indices.keys())
# Diccionario de clases del modelo
classes = list(train_generator.class_indices.keys())

cap = cv2.VideoCapture(0)  # 0 = cámara principal

while True:
    ret, frame = cap.read()
    if not ret:
        print("No se pudo acceder a la cámara.")
        break
    
    # Preprocesar la imagen igual que en el entrenamiento
    img = cv2.resize(frame, (128, 128))
    img = img / 255.0
    img = np.expand_dims(img, axis=0)

    # Predicción
    pred = model.predict(img)
    idx = np.argmax(pred)
    label = classes[idx]
    
    # Mostrar la predicción en la ventana
    cv2.putText(frame, label, (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 
                1, (0, 255, 0), 2)
    
    cv2.imshow("Reconocimiento en vivo", frame)

    # Salir con la tecla "q"
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
