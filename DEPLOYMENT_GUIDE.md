# Guía de Despliegue en la Nube con Docker

Tu proyecto Django está listo para desplegarse en la nube. Aquí te muestro las opciones gratuitas más populares:

## Opción 1: Render (RECOMENDADO - Más fácil)

### Paso 1: Prepara tu código en GitHub
```bash
# 1. Inicializa git (si no lo has hecho)
git init
git add .
git commit -m "Prepare for deployment"

# 2. Crea un repositorio en GitHub
# Luego sube tu código:
git remote add origin https://github.com/tu-usuario/tu-repo.git
git branch -M main
git push -u origin main
```

### Paso 2: Crea cuenta en Render
1. Ve a https://render.com
2. Registrate con tu cuenta de GitHub
3. Haz clic en "New" → "Web Service"
4. Conecta tu repositorio de GitHub

### Paso 3: Configura el deploy en Render
- **Name**: mi-app-django (elige un nombre único)
- **Environment**: Docker
- **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --noinput`
- **Start Command**: `gunicorn --bind 0.0.0.0:8000 unidad1.wsgi:application`

### Paso 4: Agrega variables de entorno
En Render, ve a "Environment" y agrega:
```
DEBUG=False
SECRET_KEY=tu-clave-secreta-muy-larga
ALLOWED_HOSTS=tu-app.onrender.com
```

### Paso 5: Deploy
¡Render desplegará automáticamente cuando hagas push a tu repositorio!

---

## Opción 2: Railway (También gratuito)

### Paso 1: Prepara tu código en GitHub (igual al anterior)

### Paso 2: Crea cuenta en Railway
1. Ve a https://railway.app
2. Registrate con GitHub
3. Haz clic en "Start a New Project"
4. Selecciona "Deploy from GitHub repo"
5. Elige tu repositorio

### Paso 3: Railway automáticamente:
- Detectará el Dockerfile
- Ejecutará el deploy
- Te dará una URL pública

---

## Opción 3: Google Cloud Run (Gratuito con límites)

### Paso 1: Instala Google Cloud SDK
```bash
# En Windows, descargalo de: https://cloud.google.com/sdk/docs/install
```

### Paso 2: Autentica
```bash
gcloud auth login
gcloud config set project tu-proyecto-id
```

### Paso 3: Deploy con un comando
```bash
gcloud run deploy mi-app \
  --source . \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars DEBUG=False,ALLOWED_HOSTS="tu-app.run.app"
```

---

## ¿Cuál elegir?

| Servicio | Costo | Facilidad | Ideal Para |
|----------|-------|----------|-----------|
| **Render** | Gratuito | ⭐⭐⭐⭐⭐ | Principiantes |
| **Railway** | Gratuito ($5/mes) | ⭐⭐⭐⭐ | Proyectos medianos |
| **Google Cloud Run** | Gratuito | ⭐⭐⭐ | Escalabilidad |

**Recomendación**: Usa **Render** si es tu primera vez - es la más fácil.

---

## Pasos importantes antes de desplegar

### 1. Crea un archivo `.env` SECRETO en tu máquina (nunca lo subas a GitHub):
```bash
DEBUG=False
SECRET_KEY=genera-una-clave-aleatoria-muy-larga
ALLOWED_HOSTS=localhost,127.0.0.1
```

### 2. Genera una SECRET_KEY segura:
```bash
# En Python:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 3. Crea un `.gitignore` para que los secretos NO se suban:
```
.env
.env.local
db.sqlite3
__pycache__/
*.pyc
venv/
```

---

## Prueba Local con Docker

Antes de desplegar, prueba localmente:

```bash
# 1. Construye la imagen
docker build -t mi-app-django .

# 2. Ejecuta el contenedor
docker run -p 8000:8000 -e DEBUG=True mi-app-django

# 3. Accede a http://localhost:8000
```

---

## Solución de Problemas

**Problema**: "Static files not found"
```bash
# Solución: Ejecuta esto localmente y en el servidor
python manage.py collectstatic --noinput
```

**Problema**: "ModuleNotFoundError"
```bash
# Solución: Actualiza requirements.txt
pip freeze > requirements.txt
```

**Problema**: "Connection refused en base de datos"
```bash
# Por ahora usamos SQLite que funciona en contenedores
# Para producción, configura PostgreSQL en el servicio en la nube
```

---

¿Necesitas ayuda con algún paso específico?
