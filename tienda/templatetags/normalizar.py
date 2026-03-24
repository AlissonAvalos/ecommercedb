import unicodedata
from django import template

register = template.Library()

@register.filter
def normalizar(nombre):
    # Pasar a minúsculas
    nombre = nombre.lower()
    # Quitar acentos
    nombre = ''.join(
        c for c in unicodedata.normalize('NFD', nombre)
        if unicodedata.category(c) != 'Mn'
    )
    # Reemplazar espacios por guiones bajos
    nombre = nombre.replace(" ", "_")
    return nombre