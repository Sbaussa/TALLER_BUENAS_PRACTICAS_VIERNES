# 🍔 El Nuevo Baratón — Sistema de Gestión

> Panel de administración completo para restaurantes. Control total de pedidos, mesas, productos, caja y cocina desde cualquier dispositivo.

---

## 🚀 Stack Tecnológico

| Capa | Tecnología |
|------|-----------|
| **Frontend** | React 18 + Vite + Tailwind CSS |
| **Backend** | Node.js + Express |
| **Base de datos** | PostgreSQL + Prisma ORM |
| **Tiempo real** | Socket.io |
| **Auth** | JWT (JSON Web Tokens) |
| **Hosting Frontend** | Vercel |
| **Hosting Backend + DB** | Railway |
| **Proceso local** | PM2 (arranque automático) |

---

## 📦 Módulos del Sistema

### 📊 Dashboard
- Estadísticas del día: ingresos, pedidos, ticket promedio, cancelados
- Comparación con el período anterior (% de variación)
- Gráfica de ventas por hora
- Top 5 productos más vendidos
- Top 5 categorías más vendidas
- Métodos de pago (gráfica de dona)
- Últimos 5 pedidos del día
- Filtro por día o rango de fechas

### 🪑 Mesas
- Mapa visual de todas las mesas del restaurante
- Estados en tiempo real: **Libre** ✅ / **Ocupada** 🍽️ / **Lista** 🔔
- Toca una mesa para ver el pedido activo
- Desde mesa libre → crea pedido con mesa pre-asignada
- Actualización automática vía Socket.io (sin recargar)

### 🧾 Pedidos
- Lista de pedidos con filtro por estado y fecha
- Avance de estados: `Pendiente → Preparando → Listo → Entregado`
- Modal de cobro al entregar: Efectivo / Transferencia / Tarjeta
- Cálculo automático de cambio en efectivo
- Cancelación de pedidos activos
- Impresión de ticket directo a impresora térmica 🖨️
- Notas del mesero visibles en cada pedido

### ➕ Nuevo Pedido
- Catálogo de productos agrupados por categoría
- Buscador en tiempo real por nombre
- Filtros por categoría (pills deslizables)
- Carrito con contador y totales
- Campo de mesa (pre-llenado si viene desde Mesas)
- Campo de notas para cocina
- En móvil: carrito como drawer deslizable desde abajo

### 🍳 Vista Cocina
- Pantalla dedicada sin sidebar para el cocinero
- Muestra solo pedidos `Pendiente` y `Preparando`
- Ordenados por antigüedad (más urgentes primero)
- Pedidos con +15 minutos se marcan en rojo
- **Notificación sonora** al llegar pedido nuevo (compatible iOS/Android)
- Botón "Activar sonido" para desbloquear audio en móvil
- Auto-refresh cada 20 segundos + Socket.io en tiempo real

### 🍔 Productos
- Tabla agrupada por categoría (desktop) / tarjetas (móvil)
- Crear, editar y eliminar productos
- Cambiar disponibilidad directamente desde la tabla
- Indicador visual de stock bajo (< 10 unidades)
- Solo accesible para ADMIN y CASHIER

### 🏷️ Categorías
- CRUD completo de categorías
- Muestra conteo de productos por categoría
- Bloquea eliminación si tiene productos asociados
- Solo accesible para ADMIN

### 💰 Historial de Caja
- Resumen diario completo: ingresos, pedidos, ticket promedio, cancelados
- Desglose por método de pago
- Top productos del día
- Lista detallada de todos los pedidos entregados
- **Impresión de cierre de caja** (ventana de impresión del navegador)
- Selector de fecha para ver días anteriores

### 👥 Usuarios
- CRUD completo de usuarios
- Roles: `ADMIN`, `CASHIER` (Cajero), `KITCHEN` (Cocina)
- No permite eliminar el usuario activo
- Cambio de contraseña opcional al editar
- Solo accesible para ADMIN

---

## 🔐 Roles y Permisos

| Módulo | ADMIN | CASHIER | KITCHEN |
|--------|-------|---------|---------|
| Dashboard | ✅ | ✅ | ✅ |
| Mesas | ✅ | ✅ | ❌ |
| Pedidos | ✅ | ✅ | ❌ |
| Nuevo Pedido | ✅ | ✅ | ❌ |
| Vista Cocina | ✅ | ❌ | ✅ |
| Productos | ✅ | ✅ | ❌ |
| Categorías | ✅ | ❌ | ❌ |
| Caja | ✅ | ✅ | ❌ |
| Usuarios | ✅ | ❌ | ❌ |

---

## 🖨️ Impresión Térmica

Compatible con **EPSON TM-T88V** y modelos similares.

El ticket incluye:
- Encabezado del restaurante (nombre, dirección, NIT)
- Número de pedido, fecha y hora
- Mesa o "Para llevar"
- Nombre del cajero que atendió
- Tabla de productos con precio unitario y subtotal
- Método de pago, monto recibido y cambio (si aplica)
- Total en grande
- Mensaje de despedida

La impresión se realiza vía backend local (sin diálogo del navegador) usando ESC/POS directo a través de PowerShell + winspool.

---

## 📱 Responsive

La interfaz está optimizada para:
- **PC / Laptop** — sidebar fijo, tablas completas
- **Tablet** — sidebar colapsable
- **Móvil** — menú hamburguesa, tarjetas en lugar de tablas, carrito como drawer

---

## ⚡ Tiempo Real

Socket.io conecta el frontend con el backend para:
- Actualizar la página de **Mesas** cuando se crea o cambia un pedido
- **Notificar** a la cocina con sonido cuando llega un pedido nuevo
- Actualizar la **Vista Cocina** al cambiar el estado de un pedido

---

## 🏗️ Arquitectura

```
[Celular / PC]
      │
      ▼
[Vercel — Frontend React]
      │
      ▼
[Railway — Backend Node.js + Socket.io]
      │
      ▼
[Railway — PostgreSQL]

[PC del Restaurante]
      │
      ├── PM2 (backend local — arranque automático)
      │         │
      │         └── Impresora Térmica EPSON TM-T88V
      │
      └── Accede a: https://restaurante-frontend-xi.vercel.app
```

---

## 🛠️ Instalación Local

### Requisitos
- Node.js v18+
- npm
- PostgreSQL (o usar Railway)

### Backend
```bash
cd backend
npm install
cp .env.example .env   # configurar DATABASE_URL, JWT_SECRET, etc.
npx prisma migrate deploy
npx prisma generate
node seed.js           # cargar datos iniciales
npm run dev
```

### Frontend
```bash
cd frontend
npm install
cp .env.example .env   # configurar VITE_API_URL
npm run dev
```

---

## 🔧 Variables de Entorno

### Backend `.env`
```env
DATABASE_URL=postgresql://...
JWT_SECRET=tu_clave_secreta
FRONTEND_URL=https://tu-frontend.vercel.app
PORT=3002
TOTAL_TABLES=12
```

### Frontend `.env`
```env
VITE_API_URL=https://tu-backend.up.railway.app/api
```

---

## 🌐 Producción

| Servicio | URL |
|----------|-----|
| Frontend | https://restaurante-frontend-xi.vercel.app |
| Backend | https://restaurante-production-0cb2.up.railway.app |
| Health check | /api/health |

---

## 📂 Estructura del Proyecto

```
RESTAURANTECALLE70/
├── backend/
│   ├── prisma/
│   │   └── schema.prisma
│   ├── src/
│   │   ├── controllers/
│   │   │   ├── auth.controller.js
│   │   │   ├── dashboard.controller.js
│   │   │   └── order.controller.js
│   │   ├── middlewares/
│   │   │   └── auth.middleware.js
│   │   └── routes/
│   │       ├── auth.routes.js
│   │       ├── category.routes.js
│   │       ├── cash.routes.js
│   │       ├── dashboard.routes.js
│   │       ├── order.routes.js
│   │       ├── print.routes.js
│   │       ├── product.routes.js
│   │       └── table.routes.js
│   ├── server.js
│   └── seed.js
└── frontend/
    └── src/
        ├── components/
        │   └── layout/
        │       └── Layout.jsx
        ├── context/
        │   └── AuthContext.jsx
        ├── hooks/
        │   └── useData.js
        ├── pages/
        │   ├── CashRegisterPage.jsx
        │   ├── CategoriesPage.jsx
        │   ├── DashboardPage.jsx
        │   ├── KitchenPage.jsx
        │   ├── LoginPage.jsx
        │   ├── NewOrderPage.jsx
        │   ├── OrdersPage.jsx
        │   ├── ProductsPage.jsx
        │   ├── TablesPage.jsx
        │   └── UsersPage.jsx
        └── utils/
            ├── api.js
            ├── printReceipt.js
            └── socket.js
```

---

## 👨‍💻 Desarrollado por

**Steven Baussa** — [@Sbaussa](https://github.com/Sbaussa)

Barranquilla, Colombia · 2026




