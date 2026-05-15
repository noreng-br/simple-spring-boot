# Scripts Folder

This folder contains utility scripts for interacting with and testing the Simple Spring Boot API.

## Product CLI Tool (`product_cli.py`)

A command-line interface client written in Python to perform CRUD operations on the Product API.

### Prerequisites

- Python 3.x
- `requests` library

### Installation

Install the required dependencies using pip:

```bash
pip install -r scripts/requirements.txt
```

### Usage

The script supports the following commands: `list`, `get`, `create`, `update`, and `delete`.

#### 1. List all products
Returns a JSON array of all products in the database.
```bash
python3 product_cli.py list
```

#### 2. Get a single product
Fetches a product by its ID.
```bash
python3 product_cli.py get <id>
```

#### 3. Create a product
Creates a new product. The `--name` and `--price` arguments are required.
```bash
python3 product_cli.py create --name "Product Name" --price 99.99 --desc "Optional Description"
```

#### 4. Update a product
Updates an existing product. Only the fields provided will be changed (it performs a fetch-and-merge update).
```bash
python3 product_cli.py update <id> --name "New Name" --price 75.00 --desc "New Description"
```

#### 5. Delete a product
Removes a product from the database.
```bash
python3 product_cli.py delete <id>
```

## Folder Structure

- `product_cli.py`: The main CLI application logic.
- `requirements.txt`: Python dependencies required by the scripts.
- `README.md`: This documentation file.
