# 📦 Inventory Management System

A simple and clean Inventory Management System built with **Django** and **Bootstrap** that allows users to manage products efficiently with full CRUD operations.

---

## 🚀 Features

- ✅ Add new products
- ✅ View all products in a structured table
- ✅ Update existing product details
- ✅ Delete products
- ✅ Clean and responsive UI with Bootstrap

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend language |
| Django | Web framework |
| Bootstrap | Frontend styling |
| SQLite | Default database |
| HTML/CSS | Templates |

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally:

### 1. Clone the repository
```bash
git clone https://github.com/fahadqureshi0/inventory-management-system.git
cd inventory-management-system
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv env
env\Scripts\activate

# Mac/Linux
python -m venv env
source env/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Start the development server
```bash
python manage.py runserver
```

### 6. Open in browser
```
http://127.0.0.1:8000/InventoryApp/
```

---

## 📁 Project Structure

```
inventory-management-system/
│
├── manage.py
├── requirements.txt
│
├── myproject/              # Main project folder
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
└── InventoryApp/           # Main app
    ├── models.py           # Product model
    ├── views.py            # CRUD views
    ├── urls.py             # App URLs
    ├── forms.py            # Product form
    └── templates/
        └── InventoryApp/
            ├── home.html
            ├── product_form.html
            ├── products_list.html
            └── product_confirm_delete.html
```

---

## 📌 Product Model

| Field | Type |
|---|---|
| product_id | Auto (Primary Key) |
| name | CharField |
| sku | CharField (unique) |
| price | FloatField |
| quantity | IntegerField |
| supplier | CharField |

---

## 🌐 URL Routes

| URL | Action |
|---|---|
| `/InventoryApp/` | Home page |
| `/InventoryApp/create/` | Add new product |
| `/InventoryApp/all_products/` | View all products |
| `/InventoryApp/update/<id>/` | Update a product |
| `/InventoryApp/delete/<id>/` | Delete a product |

---

## 🙋‍♂️ Author

**Your Name**
- GitHub: (https://github.com/fahadqureshi0)
- LinkedIn:(https://www.linkedin.com/in/fahad-qureshi-aa8a8727b/)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
