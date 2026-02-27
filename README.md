# 🛒 Proyecto Módulo 6 – Autenticación en Django

## 📌 Descripción
Este proyecto corresponde al **Módulo 6 – Desarrollo de Aplicaciones Web con Python Django**.

Se implementa un sistema de autenticación para un e-commerce que permite:

• Registro de usuarios  
• Inicio de sesión (Login)  
• Cierre de sesión (Logout)  
• Vista protegida (Panel del usuario)  
• Uso de PostgreSQL como base de datos  

El objetivo es demostrar el uso del sistema de autenticación de Django en una aplicación web.

---

## 👨‍💻 Autor
Sebastián Valdés  
Curso Full Stack Python  

---

## ⚙️ Requisitos

Antes de ejecutar el proyecto debes tener instalado:

• Python 3.10 o superior  
• Django 6.0.2  
• PostgreSQL  
• psycopg2-binary  
• pip  

Puedes verificar Django con:

python -m django --version

---

## 🚀 Pasos para ejecutar el proyecto

1️⃣ Descargar o clonar el proyecto

git clone URL_DEL_REPOSITORIO
cd ecommerce_m6


2️⃣ (Opcional) Crear entorno virtual

python -m venv venv
venv\Scripts\activate


3️⃣ Instalar dependencias

pip install django psycopg2-binary


4️⃣ Crear base de datos en PostgreSQL

CREATE DATABASE ecommerce_m6;


5️⃣ Configurar settings.py

Editar la sección DATABASES:

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'ecommerce_m6',
        'USER': 'postgres',
        'PASSWORD': 'tu_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


6️⃣ Aplicar migraciones

python manage.py migrate


7️⃣ Crear superusuario (opcional)

python manage.py createsuperuser


8️⃣ Ejecutar servidor

python manage.py runserver


9️⃣ Abrir navegador

http://127.0.0.1:8000/

---

## 🔗 Rutas principales del sistema

Login  
http://127.0.0.1:8000/login/

Registro  
http://127.0.0.1:8000/registro/

Panel protegido  
http://127.0.0.1:8000/panel/

Administrador Django  
http://127.0.0.1:8000/admin/

---

## 👤 Usuario de prueba

Puedes crear un usuario desde la página de registro.

Ejemplo:

Usuario: test  
Contraseña: 1234test  

También puedes usar el superusuario creado con `createsuperuser`.

---

## 🔐 Funcionamiento del sistema

1. El usuario se registra en la página /registro/  
2. Luego inicia sesión en /login/  
3. Al iniciar sesión correctamente accede al panel /panel/  
4. Si intenta entrar al panel sin login, Django lo redirige al login  
5. Puede cerrar sesión usando el botón Logout  

---

## 📸 Evidencias solicitadas

El trabajo incluye capturas de pantalla de:

• Registro de usuario  
• Inicio de sesión correcto  
• Acceso a vista protegida  

---

## 🧠 Tecnologías utilizadas

• Python  
• Django  
• PostgreSQL  
• HTML  
• Bootstrap  

---

## 📂 Estructura del proyecto

ecommerce_m6/
│
├── cuentas/
│   ├── templates/
│   ├── views.py
│   ├── forms.py
│   └── urls.py
│
├── ecommerce_m6/
│   ├── settings.py
│   └── urls.py
│
└── manage.py

---

## ✅ Estado del proyecto

✔ Sistema de autenticación funcionando  
✔ Registro de usuarios operativo  
✔ Login y Logout funcionando  
✔ Vista protegida implementada  
✔ PostgreSQL conectado  
✔ Proyecto ejecutable con runserver  

---

## ⭐ Observaciones

Este proyecto cumple con los requisitos solicitados en el Módulo 6 de Autenticación en Django.