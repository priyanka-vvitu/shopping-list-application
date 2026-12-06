# APIs Used in Shopping List Application

This project uses Flask REST APIs.

## 1. Home API
- Method: GET
- Route: /
- Description: Shows all shopping list items.

## 2. Add Item API
- Method: POST
- Route: /add
- Description: Adds a new item to the list.
- Parameters: name, qty

## 3. Delete Item API
- Method: GET
- Route: /delete/<id>
- Description: Deletes an item by ID.

## 4. Toggle Item API
- Method: GET
- Route: /toggle/<id>
- Description: Marks item as bought / not bought.

## Technology Used
- Python Flask Framework
- HTML, CSS
- Flask Jinja Templates
