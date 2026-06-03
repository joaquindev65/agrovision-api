from fastapi import FastAPI, UploadFile, File, HTTPException
from ultralytics import YOLO
from PIL import Image
import io

app = FastAPI(
    title="AgroVision API",
    description="Detección de limones en campo usando YOLOv8",
    version="1.0.0"
)

model = YOLO("model/best.pt")

@app.get("/")
def root():
    return {"status": "ok", "mensaje": "AgroVision API funcionando"}

@app.post("/detect")
async def detect(
    image: UploadFile = File(...),
    confianza_minima: float = 0.5
):
    # Validar que sea una imagen
    if image.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(
            status_code=400,
            detail=f"Formato no soportado: {image.content_type}. Usa JPEG, PNG o WebP."
        )
    
    contenido = await image.read()
    
    # Validar que el archivo no esté vacío
    if len(contenido) == 0:
        raise HTTPException(
            status_code=400,
            detail="El archivo está vacío"
        )
    
    try:
        img = Image.open(io.BytesIO(contenido))
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="No se pudo procesar la imagen, el archivo puede estar corrupto"
        )
    
    resultados = model(img)
    
    detecciones = []
    for resultado in resultados:
        for box in resultado.boxes:
            confianza = round(float(box.conf), 3)
            if confianza >= confianza_minima:
                detecciones.append({
                    "clase": model.names[int(box.cls)],
                    "confianza": confianza,
                    "bbox": [round(float(x), 2) for x in box.xyxy[0]]
                })
    
    return {
        "detecciones": detecciones,
        "total": len(detecciones),
        "confianza_minima_usada": confianza_minima
    }