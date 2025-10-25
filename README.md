# 🔬 El Blog de Brian - Divulgación Científica

Un blog moderno y elegante dedicado a la divulgación científica, construido con **Django** y **HTML/CSS**.

![Django](https://img.shields.io/badge/Django-5.2-darkgreen)
![Python](https://img.shields.io/badge/Python-3.12-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📋 Descripción

**El Blog de Brian** es una plataforma para compartir artículos de divulgación científica de forma clara y accesible. Los visitantes pueden leer artículos completos y dejar comentarios, fomentando así una comunidad interesada en la ciencia.

### ✨ Características

- 📝 **Gestión de artículos**: Crea, edita y publica artículos científicos
- 💬 **Sistema de comentarios**: Los visitantes pueden comentar en cada artículo
- 🎨 **Diseño responsive**: Se adapta perfectamente a móviles y tabletas
- 🏆 **Panel de administración**: Interfaz Django Admin para gestionar contenido
- 🔍 **SEO amigable**: URLs limpias y estructura HTML semántica
- 🌙 **Diseño moderno**: Tema minimalista y profesional

---

##  📷 Capturas


<img src="./img/captura-1.png" width="600">
<img src="./img/captura-2.png" width="600">




---

## 🚀 Tecnologías

- **Backend**: Django 5.2
- **Frontend**: HTML5, CSS3
- **Base de datos**: SQLite
- **Python**: 3.12
- **Tipografía**: Google Fonts (Merriweather, Open Sans)

---

## 📦 Instalación

### Requisitos previos

- Python 3.12+
- pip
- git

### Pasos

1. **Clona el repositorio**
```bash
git clone https://github.com/tuusuario/elblogdebrian.git
cd elblogdebrian
```

2. **Crea un entorno virtual**
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instala las dependencias**
```bash
pip install -r requirements.txt
```

4. **Realiza las migraciones**
```bash
python manage.py migrate
```

5. **Crea un superusuario (admin)**
```bash
python manage.py createsuperuser
```

6. **Inicia el servidor de desarrollo**
```bash
python manage.py runserver
```

7. **Accede a la aplicación**
- Blog: http://localhost:8000/
- Admin: http://localhost:8000/admin/

---

## 📁 Estructura del Proyecto

```
elblogdebrian/
├── manage.py
├── db.sqlite3
├── requirements.txt
├── README.md
│
├── elblogdebrian/          # Configuración principal
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── blog/                   # Aplicación principal
│   ├── models.py          # Modelos (Article, Comment)
│   ├── views.py           # Vistas
│   ├── urls.py            # URLs del blog
│   ├── forms.py           # Formularios
│   ├── admin.py           # Configuración admin
│   └── templates/
│       └── blog/
│           ├── article_list.html
│           └── article_detail.html
│
├── static/                # Archivos estáticos
│   └── css/
│       └── styles.css
│
└── templates/             # Plantillas base
    └── base.html
```

---

## 📖 Uso

### En el Panel Admin

1. Ve a `http://localhost:8000/admin/`
2. Inicia sesión con tu superusuario
3. **Artículos**: Crea nuevos artículos con título, contenido y autor
4. **Comentarios**: Modera y revisa los comentarios de los visitantes

### En el Sitio Web

1. Accede a `http://localhost:8000/`
2. Lee los últimos artículos
3. Haz clic en un artículo para leer el contenido completo
4. Deja un comentario con tu nombre, email y mensaje
5. Los comentarios aparecerán inmediatamente

---

## 🗄️ Modelos de Datos

### Article (Artículo)
```python
- title: CharField(max_length=200)
- content: TextField()
- author: CharField(max_length=100)
- created_at: DateTimeField(auto_now_add=True)
```

### Comment (Comentario)
```python
- article: ForeignKey(Article)
- name: CharField(max_length=80)
- email: EmailField()
- body: TextField()
- created_at: DateTimeField(auto_now_add=True)
```

---

## 👨‍💻 Autor

**Brian Villanueva González**

---

**Hecho con ❤️ para los amantes de la ciencia**
