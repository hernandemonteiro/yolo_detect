from ultralytics import YOLO
import cv2
import torch
print(torch.cuda.is_available())

# Carrega modelo pré-treinado
model = YOLO("yolov10n.pt")  # modelo leve

# Abre webcam
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Faz detecção
    results = model(frame)

    # Desenha resultado na imagem
    annotated_frame = results[0].plot()

    cv2.imshow("YOLO Webcam", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
