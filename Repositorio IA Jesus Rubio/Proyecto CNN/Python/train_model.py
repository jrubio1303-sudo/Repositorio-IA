import tensorflow as tf
import json
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import GlobalAveragePooling2D, Dense, BatchNormalization, Activation, Dropout

# --- 1. CONFIGURACIÓN INICIAL ---
# Define la ruta a tu conjunto de datos
data_path = r"D:\jrubi\Documents\TECNOLOGICO\9no Semestre\IA\Celebrity Faces Dataset"
IMG_SIZE = 240 # Tamaño de la imagen de entrada

# --- 2. PREPROCESAMIENTO Y AUMENTO DE DATOS ---
print("Configurando generadores de datos...")

# Generador para ENTRENAMIENTO: Incluye reescalado y AUMENTO DE DATOS
datagen_train = ImageDataGenerator(
    rescale=1./255,                 # Normalización de píxeles (ESENCIAL)
    validation_split=0.2,           # Para separar el 20%
    rotation_range=20,              # Rota la imagen hasta 20 grados
    width_shift_range=0.2,          # Desplaza horizontalmente
    height_shift_range=0.2,         # Desplaza verticalmente
    shear_range=0.2,                # Aplica cizallamiento
    zoom_range=0.2,                 # Aplica zoom aleatorio
    horizontal_flip=True,           # Volteo horizontal aleatorio
    fill_mode='nearest'             # Rellena los píxeles nuevos
)

# Generador para VALIDACIÓN: SOLO incluye reescalado
datagen_val = ImageDataGenerator(
    rescale=1./255,                 # Normalización
    validation_split=0.2            # Para separar el 20%
)

# Flujo de datos de entrenamiento
train_gen = datagen_train.flow_from_directory(
    data_path,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=32,
    class_mode="categorical",
    subset="training"
)

# Flujo de datos de validación
val_gen = datagen_val.flow_from_directory(
    data_path,
    target_size=(IMG_SIZE, IMG_SIZE),
    batch_size=32,
    class_mode="categorical",
    subset="validation"
)

num_classes = len(train_gen.class_indices)
print(f"Número de clases detectadas: {num_classes}")

# --- 3. ARQUITECTURA DEL MODELO (TRANSFER LEARNING) ---
print("Configurando modelo MobileNetV2...")

# Cargar la capa base preentrenada (MobileNetV2)
base = MobileNetV2(
    input_shape=(IMG_SIZE, IMG_SIZE, 3),
    include_top=False,  # Excluir la capa de clasificación original
    weights="imagenet"  # Usar pesos preentrenados en ImageNet
)

# Congelar la base para entrenar solo la cabeza de clasificación
base.trainable = False 

# Definición del modelo secuencial
model = Sequential([
    base,
    GlobalAveragePooling2D(),
    
    # Bloque 1: Mejorado con BatchNormalization
    Dense(128, use_bias=False), 
    BatchNormalization(), 
    Activation('relu'), 
    Dropout(0.3),
    
    # Bloque 2
    Dense(256, activation='relu'),
    Dropout(0.4),
    
    # Capa de salida para clasificación
    Dense(num_classes, activation='softmax')
])

# Mostrar resumen del modelo (opcional)
model.summary()

# --- 4. COMPILACIÓN Y ENTRENAMIENTO ---
print("Compilando el modelo...")

model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

print("Iniciando entrenamiento...")

history = model.fit(
    train_gen,
    validation_data=val_gen,
    epochs=100  # Número de épocas recomendado para el entrenamiento inicial
)

# --- 5. GUARDAR RESULTADOS ---
print("Entrenamiento finalizado. Guardando modelo y clases...")

# Guardar el modelo en formato HDF5
model.save("modelo_mobilenet_rostros_augmented.h5")

# Guardar el mapeo de clases (identidad del famoso)
with open("clases.json", "w") as f:
    json.dump(train_gen.class_indices, f)

print("Modelo y clases guardados exitosamente.")