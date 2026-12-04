# 🚀 Mi Entorno Híbrido Gratuito en la Nube

Este repositorio es el centro de control de mi infraestructura gratuita.

## 📂 Estructura de Carpetas
* **`/backend`**: Servidor universal con Docker (Python, Node, PHP, etc.). Se despliega en **Render** (permanente) o **Railway** (30 días).
* **`/frontend`**: Interfaz web (HTML, CSS, JS, React). Se despliega en **Vercel** o **Netlify** (permanente).
* **`/database`**: Consultas SQL y respaldos. La base de datos real vive en **Neon** o **Supabase** (PostgreSQL permanente).
* **`/docker-labs`**: Archivos `docker-compose.yml` para practicar Linux y servicios en **GitHub Codespaces** (60 horas/mes gratis).

## 🔄 Automatizaciones Activas
1. **GitHub -> Render / Vercel**: Cada `git push` actualiza la web y el servidor automáticamente.
2. **Cron-job.org -> Render**: Petición HTTP cada 14 minutos para evitar que el servidor gratuito se duerma.
3. **Variable clave**: `DATABASE_URL` guarda la conexión secreta hacia Neon/Supabase.
