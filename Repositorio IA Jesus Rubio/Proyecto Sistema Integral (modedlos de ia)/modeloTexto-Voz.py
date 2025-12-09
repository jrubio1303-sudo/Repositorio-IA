import cv2
import easyocr
import edge_tts
import asyncio
import os

# Configuración de la voz
VOICE = "es-MX-JorgeNeural" # Voz en español de México


#   TTS con Microsoft Edge
async def hablar_async(texto):
    try:
        comunicate = edge_tts.Communicate(texto, VOICE)
        await comunicate.save("voz.mp3")
        os.system("start voz.mp3")  # Windows reproduce mp3
    except Exception as e:
        print("Error en TTS:", e)

def hablar(texto):
    asyncio.run(hablar_async(texto))


#   OCR en Vivo con EasyOCR
reader = easyocr.Reader(["es"], gpu=False)
# Iniciar captura de video
cap = cv2.VideoCapture(0)

print("Presiona 's' para capturar y leer texto")
print("Presiona 'q' para salir")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("OCR en vivo", frame)

    key = cv2.waitKey(1) & 0xFF

    # Capturar texto
    if key == ord('s'):
        print("Procesando OCR...")

        resultado = reader.readtext(frame, detail=0)
        print("Texto Detectado: ", resultado)
        texto = " ".join(resultado).strip()

        if texto == "":
            print("No se detectó texto")
            hablar("No se detectó texto")
        else:
            print("Texto detectado:", texto)
            hablar(texto)

    # Salir
    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
