# 🧮 Calculadora IVA Chile

Calcula el IVA chileno (19%) sobre montos ingresados con historial y estadísticas.

## 🚀 Tecnologías

- **Backend:** FastAPI (Python 3.11)
- **Frontend:** Vue 3 + TailwindCSS (CDN)
- **Base de datos:** MySQL 8.0
- **Deploy:** Docker + Docker Compose

## 📋 Requisitos Previos

- Docker y Docker Compose instalados
- MySQL contenedor `mysql-miniapps` corriendo
- Puerto 8004 disponible

## 🔧 Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/Cotorr4/calculadora-iva.git
cd calculadora-iva
```

2. Construir y levantar contenedores:
```bash
docker-compose up -d --build
```

3. Acceder a la aplicación:
```
http://192.168.1.196:8004/
```

## 🗄️ Base de Datos

**Nombre:** `calculadora_iva_db`

**Conexión:**
```
Host: mysql-miniapps
Puerto: 3306 (interno Docker)
Usuario: root
Password: miniapps2025
```

**Estructura:**
```sql
CREATE TABLE calculos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    monto_neto DECIMAL(15,2) NOT NULL,
    descripcion VARCHAR(255),
    iva DECIMAL(15,2) NOT NULL,
    total DECIMAL(15,2) NOT NULL,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 📊 Estructura del Proyecto
```
calculadora-iva/
├── backend/
│   ├── main.py              # API FastAPI
│   ├── requirements.txt     # Dependencias Python
│   ├── Dockerfile          # Imagen Docker
│   └── static/
│       └── index.html      # Frontend Vue 3
├── docker-compose.yml      # Configuración Docker
└── README.md              # Documentación
```

## 🌐 Endpoints API

- `GET /` - Interfaz web
- `GET /api/calculos` - Obtener historial de cálculos
- `POST /api/calculos` - Crear nuevo cálculo
- `GET /api/estadisticas` - Obtener estadísticas generales

## 🎨 Características

- ✅ Cálculo automático de IVA (19%)
- ✅ Historial completo de cálculos
- ✅ Estadísticas en tiempo real
- ✅ Formato de moneda chileno ($)
- ✅ Interfaz moderna con gradientes púrpura/azul
- ✅ Diseño responsive
- ✅ Persistencia en base de datos MySQL

## 📝 Variables de Entorno
```env
DB_HOST=mysql-miniapps
DB_USER=root
DB_PASSWORD=miniapps2025
DB_NAME=calculadora_iva_db
```

## 🔄 Comandos Útiles

Ver logs:
```bash
docker logs calculadora-iva-backend -f
```

Reiniciar contenedor:
```bash
docker-compose restart
```

Detener aplicación:
```bash
docker-compose down
```

Acceder a la base de datos:
```bash
docker exec mysql-miniapps mysql -uroot -pminiapps2025 calculadora_iva_db
```

## 📸 Screenshots

![Calculadora IVA Chile](https://via.placeholder.com/800x600?text=Calculadora+IVA+Chile)

## 👤 Autor

Desarrollado por **Cotorr4** (Claudio Vásquez) usando Claude AI

## 📄 Licencia

MIT License
