# 📺 Junior Technical Service — POS & Taller v2.0

Sistema POS para servicio técnico y venta de repuestos de televisores.

**Stack:** React 18 + Vite | Node.js + Express | PostgreSQL + Prisma ORM | JWT Auth

---

## 🚀 Setup

### Backend
```bash
cd backend
npm install
cp .env.example .env   # configurar DATABASE_URL y JWT_SECRET
npx prisma migrate dev # crear tablas
node seed.js           # datos iniciales
npm run dev
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

---

## 🔧 Variables de Entorno

### Backend `.env`
```env
DATABASE_URL=postgresql://usuario:contraseña@localhost:5432/servicio_tecnico
JWT_SECRET=tu_clave_secreta
JWT_EXPIRES_IN=8h
FRONTEND_URL=http://localhost:5173
PORT=4000
```

---

## 🌐 Deploy en Producción

| Servicio | Plataforma |
|----------|------------|
| Frontend | Vercel |
| Backend  | Railway |
| DB       | Railway (PostgreSQL) |

### Build en Railway
```json
"build": "npx prisma generate && npx prisma migrate deploy"
```

---

## 📂 Estructura del Proyecto

```
servicio-tecnico/
├── backend/
│   ├── prisma/
│   │   └── schema.prisma
│   ├── src/
│   │   ├── controllers/
│   │   │   ├── auth.controller.js
│   │   │   ├── category.controller.js
│   │   │   ├── client.controller.js
│   │   │   ├── product.controller.js
│   │   │   ├── repair.controller.js
│   │   │   ├── report.controller.js
│   │   │   ├── sale.controller.js
│   │   │   ├── supplier.controller.js
│   │   │   └── user.controller.js
│   │   ├── middlewares/
│   │   │   └── auth.middleware.js
│   │   └── routes/
│   │       ├── auth.routes.js
│   │       ├── category.routes.js
│   │       ├── client.routes.js
│   │       ├── print.routes.js
│   │       ├── product.routes.js
│   │       ├── public.routes.js
│   │       ├── repair.routes.js
│   │       ├── report.routes.js
│   │       ├── sale.routes.js
│   │       ├── supplier.routes.js
│   │       └── user.routes.js
│   ├── server.js
│   └── seed.js
└── frontend/
    └── src/
        ├── components/
        │   └── common/
        ├── context/
        ├── pages/
        ├── services/
        ├── styles/
        └── utils/
```

---

## 🔑 Módulos

| Módulo | Descripción |
|--------|-------------|
| Dashboard | Stats, gráficas ventas, reparaciones recientes |
| POS | Punto de venta con scanner de código de barras |
| Reparaciones | Órdenes, estados, historial, impresión ticket |
| Productos | CRUD con categorías, stock, ajustes inventario |
| Clientes | Directorio con historial compras/reparaciones |
| Ventas | Historial con anulación y reversión stock |
| Proveedores | Directorio de proveedores |
| Reportes | Ventas, inventario, reparaciones por técnico |
| Usuarios | Admin: CRUD usuarios con roles |
| Landing | Página pública: cotización + rastreo equipo |

## 👤 Roles
- **ADMIN** — Acceso total
- **TECNICO** — Reparaciones
- **VENDEDOR** — POS y ventas
- **RECEPCION** — Recepción de equipos

## 🖨 Impresión Térmica
Impresión directa ESC/POS vía PowerShell + winspool.drv (EPSON TM-T88V)

---

## 👨‍💻 Desarrollado por

**Steven Baussa** — [@Sbaussa](https://github.com/Sbaussa)

Barranquilla, Colombia · 2026
