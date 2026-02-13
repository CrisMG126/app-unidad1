#!/usr/bin/env python
"""
Script para generar una SECRET_KEY segura para Django
Uso: python generate_secret_key.py
"""

from django.core.management.utils import get_random_secret_key

secret_key = get_random_secret_key()
print("\n" + "="*60)
print("NUEVA SECRET_KEY GENERADA:")
print("="*60)
print(secret_key)
print("="*60)
print("\n✅ Cópiala y pégala en tu archivo .env como:")
print(f"SECRET_KEY={secret_key}\n")
