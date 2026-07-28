# Documento de Diseño de Software (SDD)

## Sistema Básico de Inventario

**Versión:** 1.0

---

# Objetivo

Describir la arquitectura y el diseño del sistema básico de inventario.

---

# Arquitectura

El sistema utiliza una arquitectura sencilla de consola desarrollada en Python.

```
Usuario
    │
    ▼
Interfaz de Consola
    │
    ▼
Lógica del Inventario
    │
    ▼
Lista de Productos
```

---

# Componentes

## Interfaz

Permite ingresar y visualizar información del inventario.

## Lógica

Gestiona las operaciones de registro y consulta.

## Datos

Almacena temporalmente los productos en memoria.

---

# Decisiones Técnicas

- Lenguaje: Python 3.
- Control de versiones: Git.
- Repositorio remoto: GitHub.
- Línea base: v1.0.
- Arquitectura simple para facilitar el mantenimiento.