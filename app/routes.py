
from flask import Blueprint, request, jsonify
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from sqlalchemy import or_

from app import db
from app.models import Inventory
from app.services import fetch_product



inventory_bp = Blueprint(
    "inventory",
    __name__,
    url_prefix="/api"
)


def validate_inventory_data(data, creating=False):
    """Validate inventory input."""

    if not isinstance(data, dict):
        return "Request body must be a JSON object"

    if creating and not data.get("name"):
        return "Product name is required"

    if creating and "price" not in data:
        return "Product price is required"

    if "price" in data:
        if isinstance(data["price"], bool):
            return "Price must be a valid number"

        try:
            price = float(data["price"])
            if price < 0:
                return "Price cannot be negative"
        except (ValueError, TypeError):
            return "Price must be a valid number"

    if "quantity" in data:
        if isinstance(data["quantity"], bool):
            return "Quantity must be a valid integer"

        try:
            quantity = int(data["quantity"])
            if quantity != float(data["quantity"]) or quantity < 0:
                return "Quantity must be a non-negative integer"
        except (ValueError, TypeError):
            return "Quantity must be a valid integer"

    return None


# CREATE
@inventory_bp.route("/inventory", methods=["POST"])
def add_inventory():

    data = request.get_json(silent=True)

    error = validate_inventory_data(data, creating=True)

    if error:
        return jsonify({"error": error}), 400

    item = Inventory(
        name=data["name"].strip(),
        barcode=data.get("barcode"),
        category=data.get("category"),
        description=data.get("description"),
        price=float(data["price"]),
        quantity=int(data.get("quantity", 0))
    )

    try:
        db.session.add(item)
        db.session.commit()

        return jsonify({
            "message": "Inventory item added successfully",
            "item": item.to_dict()
        }), 201

    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "error": "Barcode already exists"
        }), 409

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({
            "error": "Unable to save inventory item"
        }), 500


# READ ALL
@inventory_bp.route("/inventory", methods=["GET"])
def get_inventory():

    items = Inventory.query.order_by(Inventory.id).all()

    return jsonify({
        "count": len(items),
        "items": [item.to_dict() for item in items]
    }), 200


# READ ONE
@inventory_bp.route("/inventory/<int:id>", methods=["GET"])
def get_inventory_item(id):

    item = db.session.get(Inventory, id)

    if item is None:
        return jsonify({"error": "Inventory item not found"}), 404

    return jsonify(item.to_dict()), 200


# UPDATE
@inventory_bp.route("/inventory/<int:id>", methods=["PUT"])
def update_inventory(id):

    item = db.session.get(Inventory, id)

    if item is None:
        return jsonify({"error": "Inventory item not found"}), 404

    data = request.get_json(silent=True)

    error = validate_inventory_data(data)

    if error:
        return jsonify({"error": error}), 400

    if "name" in data:
        if not isinstance(data["name"], str) or not data["name"].strip():
            return jsonify({"error": "Name cannot be empty"}), 400
        item.name = data["name"].strip()

    if "barcode" in data:
        item.barcode = data["barcode"]

    if "category" in data:
        item.category = data["category"]

    if "description" in data:
        item.description = data["description"]

    if "price" in data:
        item.price = float(data["price"])

    if "quantity" in data:
        item.quantity = int(data["quantity"])

    try:
        db.session.commit()

        return jsonify({
            "message": "Inventory updated successfully",
            "item": item.to_dict()
        }), 200

    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "Barcode already exists"}), 409

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Unable to update inventory"}), 500


# DELETE
@inventory_bp.route("/inventory/<int:id>", methods=["DELETE"])
def delete_inventory(id):

    item = db.session.get(Inventory, id)

    if item is None:
        return jsonify({"error": "Inventory item not found"}), 404

    try:
        db.session.delete(item)
        db.session.commit()

        return jsonify({
            "message": "Inventory item deleted successfully"
        }), 200

    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"error": "Unable to delete inventory item"}), 500


# SEARCH LOCAL INVENTORY
@inventory_bp.route("/inventory/search", methods=["GET"])
def search_inventory():

    query = request.args.get("q", "").strip()

    if not query:
        return jsonify({"error": "Search query is required"}), 400

    items = Inventory.query.filter(
        or_(
            Inventory.name.ilike(f"%{query}%"),
            Inventory.barcode.ilike(f"%{query}%"),
            Inventory.category.ilike(f"%{query}%")
        )
    ).all()

    return jsonify({
        "count": len(items),
        "items": [item.to_dict() for item in items]
    }), 200


# LOOK UP PRODUCT USING EXTERNAL API
@inventory_bp.route("/inventory/lookup/<string:barcode>", methods=["GET"])
def lookup_product(barcode):

    try:
        product = fetch_product(barcode)

        if product is None:
            return jsonify({
                "error": "Product not found in external API"
            }), 404

        return jsonify(product), 200

    except Exception:
        return jsonify({
            "error": "Unable to connect to external product API"
        }), 502
