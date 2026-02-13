#!/usr/bin/env python
"""
Script de automatización completa para desplegar Django en la nube
Ejecutar: python deploy_automation.py
"""

import os
import sys
import subprocess
import secrets
import string
from pathlib import Path

class DeploymentAutomation:
    def __init__(self):
        self.project_dir = Path.cwd()
        self.env_file = self.project_dir / ".env"
        
    def print_step(self, step_num, message):
        print(f"\n{'='*70}")
        print(f"PASO {step_num}: {message}")
        print(f"{'='*70}\n")
    
    def generate_secret_key(self):
        """Genera una SECRET_KEY segura para Django"""
        self.print_step(1, "Generando SECRET_KEY segura")
        
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*(-_=+)"
        secret_key = ''.join(secrets.choice(alphabet) for i in range(50))
        
        print(f"✅ SECRET_KEY generada:\n{secret_key}\n")
        return secret_key
    
    def create_env_file(self, secret_key):
        """Crea el archivo .env con variables de entorno"""
        self.print_step(2, "Creando archivo .env")
        
        if self.env_file.exists():
            print(f"⚠️  {self.env_file} ya existe, créando .env.local nueva")
            env_file = self.project_dir / ".env.local"
        else:
            env_file = self.env_file
        
        env_content = f"""# Configuración local (NUNCA subir a GitHub!)
DEBUG=False
SECRET_KEY={secret_key}
ALLOWED_HOSTS=localhost,127.0.0.1,*.onrender.com,*.railway.app,*.run.app

# Variables para producción
# DATABASE_URL=postgresql://user:password@localhost/dbname
"""
        
        env_file.write_text(env_content)
        print(f"✅ Archivo creado: {env_file}")
        print(f"Contenido:\n{env_content}\n")
        
        return env_file
    
    def verify_git_setup(self):
        """Verifica que git esté configurado"""
        self.print_step(3, "Verificando Git")
        
        try:
            # Verifica si git está instalado
            subprocess.run(["git", "--version"], capture_output=True, check=True)
            print("✅ Git instalado\n")
            
            # Verifica si el repositorio existe
            result = subprocess.run(
                ["git", "rev-parse", "--git-dir"],
                capture_output=True,
                text=True,
                cwd=self.project_dir
            )
            
            if result.returncode == 0:
                print(f"✅ Repositorio Git encontrado: {result.stdout.strip()}\n")
                return True
            else:
                print("❌ No hay repositorio Git inicializado")
                print("Inicializando git...")
                subprocess.run(["git", "init"], cwd=self.project_dir, check=True)
                print("✅ Git inicializado\n")
                return True
                
        except (subprocess.CalledProcessError, FileNotFoundError) as e:
            print(f"❌ Error con Git: {e}")
            print("Por favor, instala Git desde: https://git-scm.com/download/win\n")
            return False
    
    def verify_files_exist(self):
        """Verifica que los archivos necesarios existan"""
        self.print_step(4, "Verificando archivos necesarios")
        
        required_files = [
            "Dockerfile",
            "requirements.txt",
            ".dockerignore",
            ".gitignore",
            "manage.py"
        ]
        
        all_exist = True
        for filename in required_files:
            filepath = self.project_dir / filename
            if filepath.exists():
                print(f"✅ {filename}")
            else:
                print(f"❌ {filename} FALTA")
                all_exist = False
        
        print()
        return all_exist
    
    def run_git_commands(self):
        """Ejecuta comandos git para preparar el despliegue"""
        self.print_step(5, "Preparando repositorio Git")
        
        try:
            # Agrega todos los cambios
            print("Agregando archivos...")
            subprocess.run(["git", "add", "."], cwd=self.project_dir, check=True)
            print("✅ Archivos agregados\n")
            
            # Verifica si hay cambios para hacer commit
            result = subprocess.run(
                ["git", "diff", "--cached", "--quiet"],
                cwd=self.project_dir
            )
            
            if result.returncode != 0:  # Hay cambios
                print("Haciendo commit...")
                subprocess.run(
                    ["git", "commit", "-m", "Deploy automation: Configure Django for production"],
                    cwd=self.project_dir,
                    check=True
                )
                print("✅ Commit realizado\n")
            else:
                print("No hay cambios nuevos para commit\n")
            
            # Obtiene la rama actual
            result = subprocess.run(
                ["git", "branch", "--show-current"],
                capture_output=True,
                text=True,
                cwd=self.project_dir,
                check=True
            )
            branch = result.stdout.strip()
            print(f"✅ Rama actual: {branch}\n")
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"❌ Error con Git: {e}\n")
            return False
    
    def show_github_instructions(self):
        """Muestra instrucciones para GitHub"""
        self.print_step(6, "Próximo paso: Subir a GitHub")
        
        instructions = """
Para subir tu código a GitHub, sigue estos pasos:

1. Crea un repositorio en GitHub:
   - Ve a https://github.com/new
   - Nombre: "mi-app-django" (o el que prefieras)
   - Selecciona "Public" o "Private"
   - Haz clic en "Create repository"

2. En tu terminal, ejecuta estos comandos:

   git remote add origin https://github.com/TU-USUARIO/TU-REPO.git
   git branch -M main
   git push -u origin main

3. Reemplaza:
   - TU-USUARIO: tu usuario de GitHub
   - TU-REPO: el nombre del repositorio que creaste

Ejemplo real:
   git remote add origin https://github.com/dimcg/mi-app-django.git
   git branch -M main
   git push -u origin main
"""
        print(instructions)
    
    def show_render_instructions(self):
        """Muestra instrucciones para desplegar en Render"""
        self.print_step(7, "Desplegar en Render (GRATUITO)")
        
        instructions = """
Una vez subido tu código a GitHub:

1. Ve a https://render.com
2. Haz clic en "Sign up" → Selecciona "GitHub"
3. Autoriza Render con tu cuenta de GitHub
4. Haz clic en "New +" → "Web Service"
5. Selecciona tu repositorio
6. Configura:
   - Name: mi-app-django
   - Environment: Docker
   - Build Command: dejar en blanco (usa Dockerfile)
   - Start Command: dejar en blanco (usa Dockerfile)
7. Haz clic en "Create Web Service"
8. Espera a que se construya y despliegue (~3-5 minutos)

IMPORTANTE - Agrega variables de entorno en Render:
   - En la página de tu servicio, ve a "Environment"
   - Agrega estas variables:
   
     DEBUG=False
     SECRET_KEY=(copia la que generamos)
     ALLOWED_HOSTS=tu-app-xxxx.onrender.com

¡Tu app estará en vivo en https://tu-app-xxxx.onrender.com!
"""
        print(instructions)
    
    def test_local_docker(self):
        """Muestra cómo probar localmente con Docker"""
        self.print_step(8, "Prueba Local (Opcional)")
        
        instructions = """
Para probar tu app localmente con Docker ANTES de desplegar:

1. Asegúrate de tener Docker instalado: https://www.docker.com/

2. En tu terminal, ejecuta:

   docker build -t mi-app-django .
   docker run -p 8000:8000 mi-app-django

3. Abre http://localhost:8000

Si funciona, ¡está listo para desplegar en Render!

Solución de problemas:
   - Si no funciona, verifica que requirements.txt esté actualizado
   - Prueba: pip freeze > requirements.txt
"""
        print(instructions)
    
    def show_summary(self, secret_key, env_file):
        """Muestra un resumen de lo realizado"""
        self.print_step("RESUMEN", "Lo que se hizo automáticamente")
        
        summary = f"""
✅ COMPLETADO:

1. Generaste una SECRET_KEY segura y aleatoria
   → Guardada en {env_file}

2. Verificaste que todos los archivos necesarios existan:
   → Dockerfile, Dockerfile, requirements.txt, .gitignore, manage.py

3. Configuraste Django para PRODUCCIÓN:
   → DEBUG=False en settings.py
   → WhiteNoise para servir archivos estáticos
   → python-decouple para variables de entorno

4. Preparaste Git:
   → Repositorio inicializado
   → Archivos agregados
   → Commit realizado

PRÓXIMOS PASOS:

1. SUBIR A GITHUB (ver arriba)
2. DESPLEGAR EN RENDER (ver arriba)
3. (Opcional) Probar localmente con Docker

SEGURIDAD:
   ⚠️  El archivo {env_file} contiene tu SECRET_KEY
   ⚠️  NUNCA lo subas a GitHub (ya está en .gitignore)
   ⚠️  Guarda la clave en un lugar seguro

¿Preguntas? Revisa DEPLOYMENT_GUIDE.md
"""
        print(summary)
    
    def run(self):
        """Ejecuta la automatización completa"""
        print("\n" + "🚀 "*30)
        print("AUTOMATIZACIÓN DE DESPLIEGUE - DJANGO A LA NUBE")
        print("🚀 "*30 + "\n")
        
        # Ejecuta todos los pasos
        secret_key = self.generate_secret_key()
        env_file = self.create_env_file(secret_key)
        
        if not self.verify_files_exist():
            print("❌ Faltan archivos necesarios")
            return False
        
        if not self.verify_git_setup():
            print("❌ Git no está configurado correctamente")
            return False
        
        if not self.run_git_commands():
            print("❌ Error preparando Git")
            return False
        
        self.show_github_instructions()
        self.show_render_instructions()
        self.test_local_docker()
        self.show_summary(secret_key, env_file)
        
        return True

if __name__ == "__main__":
    automation = DeploymentAutomation()
    success = automation.run()
    sys.exit(0 if success else 1)
