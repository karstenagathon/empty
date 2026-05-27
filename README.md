# Store Inventory API

Minimal Flask backend for storing store inventory in memory.

## Run

```
pip install -r requirements.txt
python app.py
```

Server starts on `http://localhost:5000`.

## Endpoints

| Method | Path              | Description       |
| ------ | ----------------- | ----------------- |
| GET    | `/items`          | List all items    |
| GET    | `/items/<id>`     | Get one item      |
| POST   | `/items`          | Create an item    |
| PUT    | `/items/<id>`     | Update an item    |
| DELETE | `/items/<id>`     | Delete an item    |

Item shape: `{ "id": int, "name": str, "quantity": int, "price": float }`.

## Example

```
curl -X POST localhost:5000/items \
  -H 'Content-Type: application/json' \
  -d '{"name":"Apple","quantity":10,"price":0.5}'

curl localhost:5000/items
```
