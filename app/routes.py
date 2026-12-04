from flask import Blueprint, abort, current_app, jsonify, request, url_for
from sqlalchemy import text
from sqlalchemy.exc import IntegrityError, OperationalError

from .extensions import db
from .models import Item

api_bp = Blueprint("api", __name__, url_prefix="/api")

ALLOWED_FIELDS = {"name", "category", "quantity", "location"}


def validate_item(data):
    errors = {}
    unknown = sorted(set(data) - ALLOWED_FIELDS)

    if unknown:
        errors["unknown_fields"] = unknown

    name = data.get("name")
    if not isinstance(name, str) or not name.strip() or len(name.strip()) > 80:
        errors["name"] = "must be a non-empty string of at most 80 characters"

    quantity = data.get("quantity")
    if type(quantity) is not int or quantity < 0:
        errors["quantity"] = "must be an integer >= 0"

    for field, limit in (("category", 40), ("location", 80)):
        if field in data:
            value = data[field]
            if not isinstance(value, str) or not value.strip() or len(value.strip()) > limit:
                errors[field] = f"must be a non-empty string of at most {limit} characters"

    return errors


def read_payload():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        abort(400, description="Expected a JSON object")
    return data


def get_or_404(item_id):
    item = db.session.get(Item, item_id)
    if item is None:
        abort(404, description=f"Item {item_id} not found")
    return item


@api_bp.get("/health")
def health():
    try:
        db.session.execute(text("SELECT 1"))
    except OperationalError:
        db.session.rollback()
        return jsonify(
            status="error",
            database="unreachable",
            version=current_app.config["APP_VERSION"]
        ), 503

    return jsonify(
        status="ok",
        database="ok",
        version=current_app.config["APP_VERSION"]
    )


@api_bp.get("/items")
def list_items():
    try:
        page = int(request.args.get("page", "1"))
        per_page = int(request.args.get("per_page", "20"))
    except ValueError:
        abort(400, description="Pagination parameters must be integers")

    if page < 1 or per_page < 1 or per_page > 100:
        abort(400, description="Invalid pagination range")

    stmt = db.select(Item).order_by(Item.id)

    category = request.args.get("category")
    if category:
        stmt = stmt.where(Item.category == category)

    result = db.paginate(
        stmt,
        page=page,
        per_page=per_page,
        max_per_page=100,
        error_out=True,
    )

    return jsonify(
        count=len(result.items),
        items=[item.to_dict() for item in result.items],
        page=result.page,
        per_page=result.per_page,
        pages=result.pages,
        total=result.total,
    )


@api_bp.get("/items/<int:item_id>")
def get_item(item_id):
    return jsonify(get_or_404(item_id).to_dict())


@api_bp.post("/items")
def create_item():
    data = read_payload()
    errors = validate_item(data)

    if errors:
        return jsonify(
            error="Validation failed",
            details=errors,
            status=422
        ), 422

    item = Item(
        name=data["name"].strip(),
        quantity=data["quantity"],
        category=data.get("category", "general").strip(),
        location=data.get("location", "unassigned").strip()
    )

    db.session.add(item)

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        abort(409, description=f"Item '{data['name'].strip()}' already exists")

    current_app.logger.info(
        "Created item id=%s name=%s", item.id, item.name
    )

    response = jsonify(item.to_dict())
    response.status_code = 201
    response.headers["Location"] = url_for(
        "api.get_item", item_id=item.id
    )
    return response


@api_bp.put("/items/<int:item_id>")
def update_item(item_id):
    item = get_or_404(item_id)
    data = read_payload()
    errors = validate_item(data)

    if errors:
        return jsonify(
            error="Validation failed",
            details=errors,
            status=422
        ), 422

    item.name = data["name"].strip()
    item.quantity = data["quantity"]

    for field in ("category", "location"):
        if field in data:
            setattr(item, field, data[field].strip())

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        abort(409, description=f"Item '{data['name'].strip()}' already exists")

    current_app.logger.info("Updated item id=%s", item.id)

    return jsonify(item.to_dict())


@api_bp.delete("/items/<int:item_id>")
def delete_item(item_id):
    item = get_or_404(item_id)

    db.session.delete(item)
    db.session.commit()

    current_app.logger.info("Deleted item id=%s", item_id)

    return "", 204
