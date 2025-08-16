import csv
import os
import tkinter as tk
from tkinter import ttk, messagebox

ITEMS_FILE = "items.csv"
CATEGORIES_FILE = "categories.csv"
ATTRIBUTES_FILE = "attributes.csv"
LOCATIONS_FILE = "locations.csv"

def load_categories():
    categories = {}
    if os.path.exists(CATEGORIES_FILE):
        with open(CATEGORIES_FILE, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 2:
                    cat, sub = row
                    categories.setdefault(cat, []).append(sub)
    return categories

def save_categories(categories):
    with open(CATEGORIES_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for cat, subcats in categories.items():
            for sub in subcats:
                writer.writerow([cat, sub])

def load_attributes():
    attributes = {}
    if os.path.exists(ATTRIBUTES_FILE):
        with open(ATTRIBUTES_FILE, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 2:
                    attr, *values = row
                    attributes[attr] = values
    return attributes

def load_locations():
    locations = []
    if os.path.exists(LOCATIONS_FILE):
        with open(LOCATIONS_FILE, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    locations.append(row[0])
    return locations

def save_locations(locations):
    with open(LOCATIONS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for loc in locations:
            writer.writerow([loc])

def load_items():
    items = []
    if os.path.exists(ITEMS_FILE):
        with open(ITEMS_FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['quantity'] = int(row['quantity']) if row.get('quantity') else 0
                loc_str = row.get('Locations', '')
                row['Locations'] = loc_str.split(';') if loc_str else []
                items.append(row)
    return items

def save_items(items):
    if not items:
        return
    fieldnames = list({key for item in items for key in item.keys()})
    with open(ITEMS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in items:
            item_copy = dict(item)
            item_copy['Locations'] = ';'.join(item_copy.get('Locations', []))
            writer.writerow(item_copy)

class AddItemWindow(tk.Toplevel):
    def __init__(self, master, categories, attributes, locations, save_callback):
        super().__init__(master)
        self.title("Add Item")
        self.geometry("450x750")
        self.categories = categories
        self.attributes = attributes
        self.locations = locations
        self.save_callback = save_callback
        self.create_ui()

    def create_ui(self):
        ttk.Label(self, text="Name:").pack(pady=5)
        self.name_var = tk.StringVar()
        ttk.Entry(self, textvariable=self.name_var).pack(fill='x', padx=10)

        ttk.Label(self, text="Category:").pack(pady=5)
        self.cat_var = tk.StringVar()
        self.cat_menu = ttk.Combobox(self, textvariable=self.cat_var)
        self.cat_menu['values'] = list(self.categories.keys())
        self.cat_menu.pack(fill='x', padx=10)
        self.cat_menu.bind("<<ComboboxSelected>>", self.update_subcategories)

        ttk.Label(self, text="Subcategory:").pack(pady=5)
        self.sub_var = tk.StringVar()
        self.sub_menu = ttk.Combobox(self, textvariable=self.sub_var)
        self.sub_menu.pack(fill='x', padx=10)

        ttk.Label(self, text="Quantity:").pack(pady=5)
        self.qty_var = tk.IntVar(value=1)
        ttk.Entry(self, textvariable=self.qty_var).pack(fill='x', padx=10)

        ttk.Label(self, text="Locations:").pack(pady=5)
        self.loc_vars = {}
        self.loc_frame = ttk.Frame(self)
        self.loc_frame.pack(fill='x', padx=10, pady=5)
        for loc in self.locations:
            var = tk.BooleanVar()
            chk = ttk.Checkbutton(self.loc_frame, text=loc, variable=var)
            chk.pack(anchor='w')
            self.loc_vars[loc] = var

        ttk.Label(self, text="Attributes:").pack(pady=5)
        self.attr_frame = ttk.Frame(self)
        self.attr_frame.pack(fill='both', padx=10, pady=5)
        self.selected_attrs = {}
        self.current_attrs_frame = ttk.Frame(self.attr_frame)
        self.current_attrs_frame.pack(fill='both', expand=True)
        self.attr_menu = ttk.Combobox(self.attr_frame, values=list(self.attributes.keys()))
        self.attr_menu.pack(side='top', fill='x')
        ttk.Button(self.attr_frame, text="Add Attribute", command=self.add_attribute).pack(pady=5)

        ttk.Button(self, text="Save", command=self.save_item).pack(pady=10)

    def update_subcategories(self, event):
        subcats = self.categories.get(self.cat_var.get(), [])
        self.sub_menu['values'] = subcats
        if subcats:
            self.sub_menu.current(0)

    def add_attribute(self):
        attr_name = self.attr_menu.get()
        if not attr_name or attr_name in self.selected_attrs:
            return
        values = self.attributes.get(attr_name, [])
        row_frame = ttk.Frame(self.current_attrs_frame)
        row_frame.pack(fill='x', pady=2)

        ttk.Label(row_frame, text=f"{attr_name}:").pack(side='left', padx=5)

        if attr_name.lower() == "notes":
            val_widget = tk.Text(row_frame, height=5, width=30)
            val_widget.pack(side='left', padx=2)
            unit_var = None
        else:
            val_var = tk.StringVar()
            ttk.Entry(row_frame, textvariable=val_var, width=10).pack(side='left', padx=2)
            val_widget = val_var
            if values:
                unit_var = tk.StringVar()
                unit_menu = ttk.Combobox(row_frame, textvariable=unit_var, values=values, width=10)
                unit_menu.current(0)
                unit_menu.pack(side='left', padx=2)
            else:
                unit_var = None

        def remove_attr():
            self.selected_attrs.pop(attr_name, None)
            row_frame.destroy()

        ttk.Button(row_frame, text="Remove", command=remove_attr).pack(side='left', padx=5)
        self.selected_attrs[attr_name] = (val_widget, unit_var)

    def save_item(self):
        name = self.name_var.get().strip()
        category = self.cat_var.get().strip()
        subcategory = self.sub_var.get().strip()
        quantity = self.qty_var.get()
        locations = [loc for loc, var in self.loc_vars.items() if var.get()]

        if not name or not category or not subcategory or not locations:
            messagebox.showwarning("Missing data", "Please fill all required fields and select at least one location")
            return

        new_item = {
            'name': name,
            'category': category,
            'subcategory': subcategory,
            'quantity': quantity,
            'Locations': locations
        }

        for k, (val_widget, unit_var) in self.selected_attrs.items():
            if isinstance(val_widget, tk.Text):
                val = val_widget.get("1.0", tk.END).strip()
            else:
                val = val_widget.get().strip()

            if unit_var:
                unit = unit_var.get().strip()
                new_item[k] = f"{val} {unit}".strip() if val else unit
            else:
                new_item[k] = val

        self.save_callback(new_item)
        self.destroy()
