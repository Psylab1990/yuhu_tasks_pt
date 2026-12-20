# 📋 Gestor de Tareas Yuhu

> Sistema de gestión de tareas con API REST, interfaz web y notificaciones asíncronas por correo electrónico.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-6.1-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-336791)
![Celery](https://img.shields.io/badge/Celery-5.7-informational)
![Redis](https://img.shields.io/badge/Redis-7.x-red)

---

## 🎯 Descripción del proyecto

Aplicación web full-stack desarrollada como parte del **reto técnico de Yuhu Marketplace**. Permite a los usuarios:

- Crear, listar, actualizar y eliminar tareas mediante una API REST.
- Interactuar con una interfaz web sencilla.
- Recibir **notificaciones asíncronas por correo** cada vez que se crea o actualiza una tarea, procesadas con **Celery + Redis**.

---

## 🛠️ Stack tecnológico

| Componente | Tecnología | Versión |
|------------|------------|---------|
| Lenguaje | Python | 3.12 |
| Framework web | Django | 6.1 |
| API REST | Django REST Framework | 3.18 |
| Base de datos | PostgreSQL | 16 |
| Broker de mensajes | Redis | 7.x |
| Procesamiento asíncrono | Celery | 5.7 |
| Frontend | HTML5, CSS3, JavaScript (Fetch API) | - |
| Entorno | macOS (Homebrew) | - |

---

## 📦 Requisitos previos

- **Python 3.12+** → [Descargar](https://www.python.org/downloads/)
- **PostgreSQL 16** → `brew install postgresql@16`
- **Redis** → `brew install redis`
- **Git** → `brew install git`

---

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/marioquiroz/yuhu_tasks.git
cd yuhu_tasks

## 🤝 Autor

** Ing. Mario Quiroz Moreno**  
📧 mario.quiroz.tics@gmail.com  
💼 Especialista en TI | Análisis de datos | Salesforce | Analista de Experiencia del Cliente YUHU 
🔗 [GitHub](https://github.com/Psylab1990) | [LinkedIn](https://linkedin.com/in/mario-quiroz-8b1702229)

---

> 🚀 Proyecto desarrollado como parte del **reto técnico de Yuhu Marketplace** · Diciembre 2026  
> Construido con ❤️ por Mario Quiroz Moreno