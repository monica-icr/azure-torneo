# Vietnamese Fact Checking API

Proyecto de NLP utilizando Transformers, FastAPI y Docker para realizar fact checking sobre texto en vietnamita.

La aplicación fue desplegada en Microsoft Azure utilizando contenedores Docker.

---

## Tecnologías utilizadas

- Python
- FastAPI
- Docker
- Gunicorn
- PyTorch
- Hugging Face Transformers
- PhoBERT
- Azure App Service

---

## Estructura del proyecto

```text
project/
│
├── phobert_model/
├── main.py
├── train_model.py
├── api_usage.py
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```

---

## Modelo utilizado

- PhoBERT For Sequence Classification
- Modelo base: `vinai/phobert-base`

Labels:

| Label | Encoding |
|---|---|
| REFUTED | 0 |
| SUPPORTED | 1 |

---

## Dataset

Dataset utilizado para entrenamiento:

https://www.kaggle.com/datasets/haisemei/fact-checking-dataset-label

---

## Preprocessing

El preprocessing incluye:

- Eliminación de categorías no utilizadas (`NEI`)
- Normalización de labels
- Extracción del texto de evidencias
- Limpieza de espacios y caracteres innecesarios
- Conversión de múltiples evidencias en un solo contexto

---

## Entrenamiento

```bash
python train_model.py
```

---

## Ejecutar API localmente

```bash
uvicorn main:app --reload
```

Swagger Docs:

```text
http://127.0.0.1:8000/docs
```

---

## Docker Deployment

### Construir imagen

```bash
docker build -t phobert-fact-checker .
```

### Ejecutar contenedor

```bash
docker run -p 3100:3100 phobert-fact-checker
```

Swagger Docs:

```text
http://localhost:3100/docs
```

---

## Endpoint

### POST `/predict`

Request:

```json
{
    "claim": "Hà Nội sẽ hỗ trợ người dân chuyển đổi từ xe máy xăng sang xe điện.",
    "evidence": "Theo dự thảo của UBND TP.Hà Nội, người dân khi chuyển sang xe điện có thể được hỗ trợ tối đa 5 triệu đồng."
}
```

Response:

```json
{
    "predicted_label": "SUPPORTED",
    "class_id": 1,
    "probabilities": {
        "REFUTED": 0.1834,
        "SUPPORTED": 0.8166
    }
}
```

---

## Uso de la API

El archivo `api_usage.py` contiene un ejemplo de consumo de la API utilizando `requests`.

---

## requirements.txt

```text
fastapi==0.115.0
uvicorn==0.30.6
gunicorn==23.0.0

numpy<2

torch==2.2.2
transformers==4.38.2

safetensors==0.4.2

requests
```

---

## Conceptos implementados

- Transformers
- Fine-tuning
- Tokenization
- Sequence Classification
- Fact Checking
- REST APIs
- Docker containerization
- Azure cloud deployment

---

## Notas

El modelo entrenado (`phobert_model/`) normalmente no se incluye en repositorios públicos debido a su tamaño.
