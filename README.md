# 🍋 AgroVision API

REST API para detección de limones en campo usando YOLOv8, desplegada en AWS EC2.

## Demo en vivo
http://18.188.108.252:8000/docs


## Métricas del modelo

| Métrica | Valor |
|---------|-------|
| mAP50 | 0.884 |
| Precisión | 0.857 |
| Recall | 0.807 |

Modelo entrenado con ~2.100 imágenes reales de campo (limones en árbol con oclusión de hojas). Dataset combinado con CitDet para mayor robustez ante oclusión parcial.

## Tecnologías

- **YOLOv8s** — detección de objetos
- **FastAPI** — framework REST
- **Docker** — containerización
- **AWS EC2** — despliegue en nube

## Endpoints

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/` | Estado de la API |
| POST | `/detect` | Detección de limones en imagen |

### Ejemplo de respuesta `/detect`

```json
{
  "detecciones": [
    {
      "clase": "limon",
      "confianza": 0.832,
      "bbox": [91.75, 31.77, 111.53, 56.96]
    }
  ],
  "total": 1,
  "confianza_minima_usada": 0.5
}
```

## Instalación local

```bash
git clone https://github.com/joaquindev65/agrovision-api
cd agrovision-api
uv sync
```

Descarga el modelo desde [Hugging Face](https://huggingface.co/joaquindev65/agrovision-lemon-yolov8/tree/main) y colócalo en `model/best.pt`.

```bash
uvicorn app.main:app --reload
```

## Docker

```bash
docker build -t agrovision-api .
docker run -p 8000:8000 agrovision-api
```