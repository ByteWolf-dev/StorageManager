import tkinter as tk
from tkinter import ttk, messagebox
from data_manager import save_items

def setup_main_tab(app):
    app.tab_control = ttk.Notebook(app)
    app.main_tab = ttk.Frame(app.tab_control)
    app.settings_tab = ttk.Frame(app.tab_control)
    app.tab_control.add(app.main_tab, text='Main')
    app.tab_control.add(app.settings_tab, text='Settings')
    app.tab_control.pack(expand=1, fill='both')

    search_frame = ttk.Frame(app.main_tab)
    search_frame.pack(fill='x', padx=5, pady=5)

    ttk.Label(search_frame, text="Search:").pack(side='left')
    app.search_var = tk.StringVar()
    app.search_var.trace_add('write', lambda *args: refresh_list(app))
    ttk.Entry(search_frame, textvariable=app.search_var).pack(side='left', fill='x', expand=True, padx=5)

    ttk.Label(search_frame, text="Category:").pack(side='left', padx=5)
    app.category_var = tk.StringVar()
    app.category_menu = ttk.Combobox(search_frame, textvariable=app.category_var, state="readonly")
    app.category_menu['values'] = ["All"] + list(app.categories.keys())
    app.category_menu.current(0)
    app.category_menu.bind("<<ComboboxSelected>>", lambda e: refresh_list(app))
    app.category_menu.pack(side='left')

    ttk.Label(search_frame, text="Subcategory:").pack(side='left', padx=5)
    app.subcategory_var = tk.StringVar()
    app.subcategory_menu = ttk.Combobox(search_frame, textvariable=app.subcategory_var, state="readonly")
    app.subcategory_menu['values'] = ["All"]
    app.subcategory_menu.current(0)
    app.subcategory_menu.bind("<<ComboboxSelected>>", lambda e: refresh_list(app))
    app.subcategory_menu.pack(side='left')

    app.listbox = tk.Listbox(app.main_tab)
    app.listbox.pack(side='left', fill='both', expand=True, padx=5, pady=5)
    app.listbox.bind("<<ListboxSelect>>", lambda e: show_item_details(app))

    app.details_text = tk.Text(app.main_tab, width=50)
    app.details_text.pack(side='left', fill='y', padx=5, pady=5)
    app.details_text.config(state='disabled')

    btn_frame = ttk.Frame(app.main_tab)
    btn_frame.pack(fill='x', padx=5, pady=5)
    ttk.Button(btn_frame, text="Add Item", command=app.add_item_window).pack(side='left', padx=5)
    ttk.Button(btn_frame, text="Increase Quantity", command=lambda: change_quantity(app, 1)).pack(side='left', padx=5)
    ttk.Button(btn_frame, text="Decrease Quantity", command=lambda: change_quantity(app, -1)).pack(side='left', padx=5)

def refresh_list(app):
    search_text = app.search_var.get().lower()
    selected_cat = app.category_var.get()
    selected_sub = app.subcategory_var.get()

    if selected_cat != "All":
        subcats = ["All"] + app.categories.get(selected_cat, [])
    else:
        subcats = ["All"]
    app.subcategory_menu['values'] = subcats

    if selected_sub not in subcats:
        app.subcategory_menu.current(0)
        selected_sub = "All"

    selected_cat_lower = selected_cat.lower()
    selected_sub_lower = selected_sub.lower()

    selected_name = None
    sel = app.listbox.curselection()
    if sel:
        selected_name = app.listbox.get(sel[0])

    app.listbox.delete(0, tk.END)
    for item in app.items:
        name = item.get('name', '')
        category = item.get('category', '')
        subcategory = item.get('subcategory', '')

        if search_text and search_text not in name.lower():
            continue
        if selected_cat != "All" and category.lower() != selected_cat_lower:
            continue
        if selected_sub != "All" and subcategory.lower() != selected_sub_lower:
            continue

        app.listbox.insert(tk.END, name)

    if selected_name:
        for i, name in enumerate(app.listbox.get(0, tk.END)):
            if name == selected_name:
                app.listbox.selection_set(i)
                app.listbox.activate(i)
                break

def show_item_details(app):
    selection = app.listbox.curselection()
    if not selection:
        return
    name = app.listbox.get(selection[0])
    item = next((i for i in app.items if i.get('name', '') == name), None)
    if item:
        details = f"Name: {item.get('name', '')}\nCategory: {item.get('category', '')}\nSubcategory: {item.get('subcategory', '')}\nQuantity: {item.get('quantity', 0)}\n"
        details += f"Locations: {', '.join(item.get('locations', []))}\n"
        for key, value in item.items():
            if key.lower() not in ['name', 'category', 'subcategory', 'quantity', 'locations']:
                details += f"{key}: {value}\n"
        app.details_text.config(state='normal')
        app.details_text.delete("1.0", tk.END)
        app.details_text.insert(tk.END, details)
        app.details_text.config(state='disabled')

def change_quantity(app, delta):
    selection = app.listbox.curselection()
    if not selection:
        messagebox.showwarning("No selection", "Please select an item")
        return
    name = app.listbox.get(selection[0])
    for item in app.items:
        if item.get('name', '') == name:
            item['quantity'] = max(0, item.get('quantity', 0) + delta)
            break
    save_items(app.items)
    refresh_list(app)
    for i, item_name in enumerate(app.listbox.get(0, tk.END)):
        if item_name == name:
            app.listbox.selection_set(i)
            app.listbox.activate(i)
            break
    show_item_details(app)
