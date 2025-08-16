import tkinter as tk
from tkinter import ttk, messagebox
from data_manager import save_categories, save_locations

def setup_settings_tab(app):
    ttk.Label(app.settings_tab, text="Add New Category/Subcategory").pack(pady=10)
    app.new_cat_var = tk.StringVar()
    app.new_sub_var = tk.StringVar()
    ttk.Entry(app.settings_tab, textvariable=app.new_cat_var).pack(pady=5)
    ttk.Entry(app.settings_tab, textvariable=app.new_sub_var).pack(pady=5)
    ttk.Button(app.settings_tab, text="Add Category/Subcategory", command=app.add_category).pack(pady=5)

    ttk.Label(app.settings_tab, text="Add New Location").pack(pady=10)
    app.new_location_var = tk.StringVar()
    ttk.Entry(app.settings_tab, textvariable=app.new_location_var).pack(pady=5)
    ttk.Button(app.settings_tab, text="Add Location", command=app.add_location).pack(pady=5)

def add_category(app):
    cat = app.new_cat_var.get().strip()
    sub = app.new_sub_var.get().strip()
    if not cat or not sub:
        messagebox.showwarning("Input Error", "Please enter both category and subcategory")
        return
    if cat not in app.categories:
        app.categories[cat] = []
    if sub not in app.categories[cat]:
        app.categories[cat].append(sub)
    save_categories(app.categories)
    app.category_menu['values'] = ["All"] + list(app.categories.keys())
    messagebox.showinfo("Saved", "Category/Subcategory added!")

def add_location(app):
    loc = app.new_location_var.get().strip()
    if not loc:
        messagebox.showwarning("Input Error", "Please enter a location")
        return
    if loc not in app.locations:
        app.locations.append(loc)
        save_locations(app.locations)
        messagebox.showinfo("Saved", "Location added!")
    app.new_location_var.set("")
