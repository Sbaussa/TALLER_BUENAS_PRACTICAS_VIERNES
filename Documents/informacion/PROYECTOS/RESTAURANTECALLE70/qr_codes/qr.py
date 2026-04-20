#!/usr/bin/env python3
"""
Generador de códigos QR para URLs
Uso: python generar_qr.py
"""

import qrcode
from PIL import Image
import os
import sys


def generar_qr(url: str, nombre_archivo: str = "codigo_qr", carpeta: str = "qr_codes") -> str:
    """
    Genera un código QR a partir de una URL y lo guarda como imagen PNG.

    Args:
        url: La URL a codificar en el QR.
        nombre_archivo: Nombre del archivo (sin extensión).
        carpeta: Carpeta donde se guardará el QR.

    Returns:
        Ruta del archivo generado.
    """
    os.makedirs(carpeta, exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # Alta corrección de errores
        box_size=10,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    imagen = qr.make_image(fill_color="black", back_color="white")

    ruta = os.path.join(carpeta, f"{nombre_archivo}.png")
    imagen.save(ruta)

    return ruta


def generar_qr_con_logo(url: str, ruta_logo: str, nombre_archivo: str = "qr_con_logo", carpeta: str = "qr_codes") -> str:
    """
    Genera un código QR con un logo/imagen al centro.

    Args:
        url: La URL a codificar.
        ruta_logo: Ruta de la imagen del logo.
        nombre_archivo: Nombre del archivo de salida.
        carpeta: Carpeta donde guardar el QR.

    Returns:
        Ruta del archivo generado.
    """
    os.makedirs(carpeta, exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    imagen_qr = qr.make_image(fill_color="black", back_color="white").convert("RGBA")

    logo = Image.open(ruta_logo).convert("RGBA")

    tamaño_max_logo = imagen_qr.size[0] // 4
    logo.thumbnail((tamaño_max_logo, tamaño_max_logo), Image.LANCZOS)

    pos_x = (imagen_qr.size[0] - logo.size[0]) // 2
    pos_y = (imagen_qr.size[1] - logo.size[1]) // 2
    imagen_qr.paste(logo, (pos_x, pos_y), logo)

    ruta = os.path.join(carpeta, f"{nombre_archivo}.png")
    imagen_qr.save(ruta)

    return ruta


def generar_qr_coloreado(url: str, color_frente: str, color_fondo: str,
                          nombre_archivo: str = "qr_color", carpeta: str = "qr_codes") -> str:
    """
    Genera un código QR con colores personalizados.

    Args:
        url: La URL a codificar.
        color_frente: Color del código (ej: "darkblue", "#1a1a2e").
        color_fondo: Color del fondo (ej: "white", "#f0f0f0").
        nombre_archivo: Nombre del archivo de salida.
        carpeta: Carpeta donde guardar el QR.

    Returns:
        Ruta del archivo generado.
    """
    os.makedirs(carpeta, exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    imagen = qr.make_image(fill_color=color_frente, back_color=color_fondo)

    ruta = os.path.join(carpeta, f"{nombre_archivo}.png")
    imagen.save(ruta)

    return ruta


def generar_multiples_qr(urls: dict, carpeta: str = "qr_codes") -> list:
    """
    Genera múltiples códigos QR a partir de un diccionario {nombre: url}.

    Args:
        urls: Diccionario con {nombre_archivo: url}.
        carpeta: Carpeta donde guardar los QR.

    Returns:
        Lista de rutas de archivos generados.
    """
    rutas = []
    for nombre, url in urls.items():
        ruta = generar_qr(url, nombre, carpeta)
        rutas.append(ruta)
        print(f"  ✓ {nombre} → {ruta}")
    return rutas


# ─── Ejemplos de uso ────────────────────────────────────────────────────────

if __name__ == "__main__":

    print("\n🔹 1. QR básico")
    ruta = generar_qr(
        url="https://restaurante-frontend-xi.vercel.app/login",
        nombre_archivo="mi_sitio_web"
    )
    print(f"   Guardado en: {ruta}")

    print("\n🔹 2. QR con colores personalizados")
    ruta = generar_qr_coloreado(
        url="https://www.ejemplo.com/contacto",
        color_frente="#1a237e",
        color_fondo="#e8eaf6",
        nombre_archivo="qr_azul"
    )
    print(f"   Guardado en: {ruta}")

    print("\n🔹 3. Múltiples QR de una vez")
    mis_urls = {
        "inicio":     "https://www.misitioweb.com",
        "productos":  "https://www.misitioweb.com/productos",
        "contacto":   "https://www.misitioweb.com/contacto",
        "instagram":  "https://www.instagram.com/mi_usuario",
        "whatsapp":   "https://wa.me/573001234567",
    }
    rutas = generar_multiples_qr(mis_urls)
    print(f"   Total generados: {len(rutas)} QR codes")

    # Ejemplo con logo (descomenta si tienes un logo):
    # print("\n🔹 4. QR con logo")
    # ruta = generar_qr_con_logo(
    #     url="https://www.misitioweb.com",
    #     ruta_logo="logo.png",
    #     nombre_archivo="qr_con_logo"
    # )
    # print(f"   Guardado en: {ruta}")

    print("\n✅ ¡Listo! Todos los QR fueron guardados en la carpeta 'qr_codes/'.\n")