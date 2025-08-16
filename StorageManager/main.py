import tkinter as tk
from data_manager import load_categories, load_attributes, load_items, load_locations, save_items
from item_window import AddItemWindow

class StorageApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Storage Tracker")
        self.geometry("1000x600")

        self.categories = load_categories()
        self.attributes = load_attributes()
        self.locations = load_locations()
        self.items = load_items()

        self.create_ui()
        self.refresh_list()

    def create_ui(self):
        import ui_main_tab, ui_settings_tab
        ui_main_tab.setup_main_tab(self)
        ui_settings_tab.setup_settings_tab(self)

    def refresh_list(self):
        from ui_main_tab import refresh_list
        refresh_list(self)

    def show_item_details(self, event):
        from ui_main_tab import show_item_details
        show_item_details(self, event)

    def add_item_window(self):
        AddItemWindow(self, self.categories, self.attributes, self.locations, save_callback=self.add_item_to_list)

    def add_item_to_list(self, item):
        self.items.append(item)
        save_items(self.items)
        self.refresh_list()

    def change_quantity(self, delta):
        from ui_main_tab import change_quantity
        change_quantity(self, delta)

    def add_category(self):
        from ui_settings_tab import add_category
        add_category(self)

    def add_location(self):
        from ui_settings_tab import add_location
        add_location(self)

if __name__ == "__main__":
    app = StorageApp()
    app.mainloop()
