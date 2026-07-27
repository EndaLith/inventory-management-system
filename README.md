# 📦 Inventory Management System

A desktop inventory management application built with Python, SQLite, and Tkinter. Supports full CRUD operations (Create, Read, Update, Delete) with a clean, color-coded graphical interface.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)

## 📸 Preview

<img width="750" height="583" alt="inventory-management-systemt" src="https://github.com/user-attachments/assets/d8068f00-51da-4f5c-bfdf-0464c21c50a2" />

## ✨ Features

- **Full CRUD operations** — add, view, update, and delete products
- **SQLite database** — persistent local storage using Python's built-in `sqlite3` module
- **Sortable table** — click any column header to sort ascending/descending
- **Low stock highlighting** — products below 10 units are automatically highlighted in red
- **Input validation** — error handling for invalid numeric input
- **Object-Oriented Design** — products are represented as `Product` class instances

## 🛠️ Built With

- **Python 3**
- `sqlite3` — database storage and SQL queries (INSERT, SELECT, UPDATE, DELETE)
- `tkinter` / `ttk` — graphical interface and styled table (Treeview)

## 🚀 How to Run

```bash
python inventory_app.py
```

No external dependencies required — everything used is part of Python's standard library.

## 📚 What I Learned

This project was built as a hands-on introduction to SQL and database-driven applications:
- Writing and executing SQL queries (`INSERT`, `SELECT`, `UPDATE`, `DELETE`, `WHERE`) from Python
- Using parameterized queries to prevent SQL injection
- Structuring a GUI application with reusable functions
- Building an interactive, sortable table with `ttk.Treeview`

---

*Part of my Python learning journey — feedback welcome!*
