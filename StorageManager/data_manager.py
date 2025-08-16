import csv
import os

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
                    cat = cat.strip()
                    sub = sub.strip()
                    categories.setdefault(cat, []).append(sub)
    return categories

def save_categories(categories):
    with open(CATEGORIES_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for cat, subcats in categories.items():
            for sub in subcats:
                writer.writerow([cat.strip(), sub.strip()])

def load_attributes():
    attributes = {}
    if os.path.exists(ATTRIBUTES_FILE):
        with open(ATTRIBUTES_FILE, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 2:
                    attr, *values = row
                    attr = attr.strip()
                    values = [v.strip() for v in values]
                    attributes[attr] = values
    return attributes

def load_locations():
    locations = []
    if os.path.exists(LOCATIONS_FILE):
        with open(LOCATIONS_FILE, newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    locations.append(row[0].strip())
    return locations

def save_locations(locations):
    with open(LOCATIONS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for loc in locations:
            writer.writerow([loc.strip()])

def load_items():
    items = []
    if os.path.exists(ITEMS_FILE):
        with open(ITEMS_FILE, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                item = {k.lower(): (v.strip() if v else '') for k, v in row.items() if k}
                item.setdefault('name', '')
                item.setdefault('category', '')
                item.setdefault('subcategory', '')
                item.setdefault('quantity', 0)
                item.setdefault('locations', '')
                item['category'] = item['category'].strip()
                item['subcategory'] = item['subcategory'].strip()
                try:
                    item['quantity'] = int(item['quantity'])
                except (ValueError, TypeError):
                    item['quantity'] = 0
                loc_str = item.get('locations', '')
                item['locations'] = [l.strip() for l in loc_str.split(';')] if loc_str else []
                items.append(item)
    return items

def save_items(items):
    if not items:
        return
    fieldnames = list({key for item in items for key in item.keys() if key})
    if 'name' in fieldnames:
        fieldnames.remove('name')
        fieldnames.insert(0, 'name')
    with open(ITEMS_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for item in items:
            item_copy = dict(item)
            if 'locations' in item_copy:
                item_copy['locations'] = ';'.join([l.strip() for l in item_copy.get('locations', [])])
            if 'category' in item_copy:
                item_copy['category'] = item_copy['category'].strip()
            if 'subcategory' in item_copy:
                item_copy['subcategory'] = item_copy['subcategory'].strip()
            writer.writerow(item_copy)
