# 🍸 Bartender API

API REST desarrollada con **FastAPI** para la gestión de cócteles, ingredientes y cristalería.  
Pensada para bartenders, bares y proyectos gastronómicos modernos 🔥

---

## 🚀 Tecnologías utilizadas

- 🐍 **Python 3.10+**
- ⚡ **FastAPI**
- 🗄️ **SQLAlchemy (ORM)**
- 📦 **Pydantic**
- 🐬 **MySQL / MariaDB**
- 🌐 **Uvicorn**

---

## 📂 Estructura del proyecto

app/
├── main.py
├── database.py
├── models/
│ ├── Coctel.py
│ ├── Ingrediente.py
│ ├── Vaso.py
│ └── association.py
├── schemas/
│ ├── coctel_schema.py
│ ├── ingrediente_schema.py
│ └── vaso_schema.py
├── crud/
│ ├── crud_coctel.py
│ ├── crud_ingrediente.py
│ └── crud_vaso.py
└── routers/
├── cocteles_router.py
├── ingredientes_router.py
└── vasos_router.py

---

## 🧠 Modelo de datos

### 🍹 Cóctel
- Un cóctel puede tener **muchos ingredientes** (Many to Many)
- Un cóctel pertenece a **un solo vaso** (Many to One)

### 🧪 Ingrediente
- Un ingrediente puede estar en **muchos cócteles**

### 🥃 Vaso
- Un vaso puede tener **muchos cócteles**

---

## 🔗 Relaciones

- 🍹 ↔ 🧪 **Many to Many** (`coctel_ingrediente`)
- 🍹 → 🥃 **Many to One**

---

## ▶️ Ejecutar el proyecto

### 1️⃣ Activar entorno (ejemplo con Conda)
```bash
conda activate base

