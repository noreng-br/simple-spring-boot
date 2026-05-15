import requests
import argparse
import json
import sys

BASE_URL = "http://localhost:8080/api/products"

def list_products():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}")

def get_product(product_id):
    response = requests.get(f"{BASE_URL}/{product_id}")
    if response.status_code == 200:
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}")

def create_product(name, price, description):
    data = {
        "name": name,
        "price": price,
        "description": description
    }
    response = requests.post(BASE_URL, json=data)
    if response.status_code in [200, 201]:
        print("Product created successfully:")
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}")

def update_product(product_id, name=None, price=None, description=None):
    # First get current product to merge updates
    current = requests.get(f"{BASE_URL}/{product_id}").json()
    
    data = {
        "name": name if name else current.get("name"),
        "price": price if price is not None else current.get("price"),
        "description": description if description else current.get("description")
    }
    
    response = requests.put(f"{BASE_URL}/{product_id}", json=data)
    if response.status_code == 200:
        print("Product updated successfully:")
        print(json.dumps(response.json(), indent=2))
    else:
        print(f"Error: {response.status_code} - {response.text}")

def delete_product(product_id):
    response = requests.delete(f"{BASE_URL}/{product_id}")
    if response.status_code == 204:
        print(f"Product {product_id} deleted successfully.")
    else:
        print(f"Error: {response.status_code} - {response.text}")

def main():
    parser = argparse.ArgumentParser(description="Product API CLI Client")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # List command
    subparsers.add_parser("list", help="List all products")

    # Get command
    get_parser = subparsers.add_parser("get", help="Get a product by ID")
    get_parser.add_argument("id", type=int, help="Product ID")

    # Create command
    create_parser = subparsers.add_parser("create", help="Create a new product")
    create_parser.add_argument("--name", required=True, help="Product name")
    create_parser.add_argument("--price", type=float, required=True, help="Product price")
    create_parser.add_argument("--desc", help="Product description")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a product")
    update_parser.add_argument("id", type=int, help="Product ID")
    update_parser.add_argument("--name", help="New name")
    update_parser.add_argument("--price", type=float, help="New price")
    update_parser.add_argument("--desc", help="New description")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a product")
    delete_parser.add_argument("id", type=int, help="Product ID")

    args = parser.parse_args()

    if args.command == "list":
        list_products()
    elif args.command == "get":
        get_product(args.id)
    elif args.command == "create":
        create_product(args.name, args.price, args.desc)
    elif args.command == "update":
        update_product(args.id, args.name, args.price, args.desc)
    elif args.command == "delete":
        delete_product(args.id)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
