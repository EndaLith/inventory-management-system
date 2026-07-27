import sqlite3
import tkinter as tk
from tkinter import ttk,messagebox

connection=sqlite3.connect("inventory.db")
cursor=connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL
)
""")

connection.commit()
connection.close()

class Product:
    def __init__(self,name,quantity,price):
        self.name=name
        self.quantity=quantity
        self.price=price
def add_product(product):
    connection=sqlite3.connect("inventory.db")
    cursor=connection.cursor()

    cursor.execute(
        "INSERT INTO products (name,quantity,price) VALUES (?,?,?)",
        (product.name,product.quantity,product.price)
    )

    connection.commit()
    connection.close()    

def update_quantity(product_id,new_quantity):
    connection=sqlite3.connect("inventory.db")
    cursor=connection.cursor()
    cursor.execute(
        "UPDATE products SET quantity=? WHERE id=?",(new_quantity,product_id)
    )
    connection.commit()
    connection.close()
def delete_product(product_id):
    connection=sqlite3.connect("inventory.db")
    cursor=connection.cursor()
    cursor.execute(
        "DELETE FROM products WHERE id=?",(product_id,)
    )
    connection.commit()
    connection.close()    

window=tk.Tk()
window.title("Inventory Management System")
window.geometry("750x550")
window.configure(bg="#1e1e2f")

#Entry Sides

form_frame=tk.Frame(window,bg="#1e1e2f")
form_frame.pack(pady=15)

tk.Label(form_frame,text="Product Name:",bg="#1e1e2f",fg="white").grid(row=0,column=0,padx=5,pady=5)
name_entry=tk.Entry(form_frame)
name_entry.grid(row=0,column=1,padx=5,pady=5)

tk.Label(form_frame,text="Quantity:",bg="#1e1e2f",fg="white").grid(row=0,column=2,padx=5,pady=5)
quantity_entry=tk.Entry(form_frame)
quantity_entry.grid(row=0,column=3,padx=5,pady=5)

tk.Label(form_frame,text="Price:",bg="#1e1e2f",fg="white").grid(row=0,column=4,padx=5,pady=5)
price_entry=tk.Entry(form_frame)
price_entry.grid(row=0,column=5,padx=5,pady=5)

style=ttk.Style()
style.theme_use("clam")
style.configure(
    "Treeview",
    background="#2c2c3e",
    foreground="white",
    fieldbackground="#2c2c3e",
    rowheight=28,
    borderwidth=1
)
style.configure(
    "Treeview.Heading",
    background="#3498db",
    foreground="white",
    font=("Arial",10,"bold"),
    borderwidth=1
)
style.map("Treeview",background=[("selected","#f39c12")])

#Table(Treeview)

columns=("id","name","quantity","price")
tree=ttk.Treeview(window,columns=columns,show="headings")
def sort_column(col,reverse):
    data=[(tree.set(k,col),k) for k in tree.get_children("")]
    try:
        data.sort(key=lambda t:float(t[0]),reverse=reverse)
    except ValueError:
        data.sort(key=lambda t:t[0],reverse=reverse)
    for index,(val,k) in enumerate(data):
        tree.move(k,"",index)
    tree.heading(col,command=lambda:sort_column(col,not reverse))            
tree.heading("id",text="ID",command=lambda: sort_column("id", False))
tree.heading("name",text="Product Name",command=lambda:sort_column("name",False))
tree.heading("quantity",text="Quantity",command=lambda: sort_column("quantity", False))
tree.heading("price",text="Price",command=lambda: sort_column("price", False))


tree.column("id",width=50,minwidth=50,anchor="center")
tree.column("name",width=250,minwidth=150,anchor="w")
tree.column("quantity",width=100,minwidth=80,anchor="center")
tree.column("price",width=100,minwidth=80,anchor="center")

tree.pack(fill="both",expand=True,padx=20,pady=20)

tree.tag_configure("low_stock",background="#e74c4c",foreground="white")
tree.tag_configure("normal_stock",background="#2c2c3e",foreground="white")

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)

    connection=sqlite3.connect("inventory.db")
    cursor=connection.cursor()
    cursor.execute("SELECT * FROM products")
    rows=cursor.fetchall()
    connection.close()

    for row in rows:
        tag="low_stock" if row[2]<10 else"normal_stock"
        tree.insert("","end",values=row,tags=(tag,))
def handle_add():
    name=name_entry.get()
    try:
        quantity=int(quantity_entry.get())
        price=float(price_entry.get())
        new_product=Product(name,quantity,price)
        add_product(new_product)
        refresh_table()
        name_entry.delete(0,tk.END)
        quantity_entry.delete(0,tk.END)
        price_entry.delete(0,tk.END)
    except ValueError:
        messagebox.showerror("Error", "Quantity and price must be numeric values.")
def handle_delete():
    selected=tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a product to delete.")
        return
    item=tree.item(selected[0])
    product_id=item["values"][0]
    delete_product(product_id)
    refresh_table()
def handle_update():
    selected=tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a product to update.")
        return
    item=tree.item(selected[0])
    product_id=item["values"][0]
    try:
        new_quantity=int(quantity_entry.get())
        update_quantity(product_id,new_quantity)
        refresh_table()
        quantity_entry.delete(0,tk.END)
    except ValueError:
        messagebox.showerror("Error", "Quantity must be a numeric value.")
        
#Buttons
button_frame=tk.Frame(window,bg="#1e1e2f")
button_frame.pack(pady=10)

add_button=tk.Button(button_frame,text="Add Product",command=handle_add,bg="#3498db",fg="white",padx=10)
add_button.grid(row=0,column=0,padx=10)

delete_button=tk.Button(button_frame,text="Delete Selected",command=handle_delete,bg="#e74c4c",fg="white",padx=10)
delete_button.grid(row=0,column=1,padx=10)

update_button=tk.Button(button_frame,text="Update Selected",command=handle_update,bg="#f39c12",fg="white",padx=10)   
update_button.grid(row=0,column=2,padx=10) 

refresh_table()
window.mainloop()

               