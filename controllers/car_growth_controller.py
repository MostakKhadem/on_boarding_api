from flask import Blueprint, request, jsonify
from services.car_growth_service import fetch_car_growth
from utils.parsing import parse_year

car_growth_bp = Blueprint("car_growth", __name__)

@car_growth_bp.get("/car_growth")
def get_car_growth():
    # Required: from, to (accept YYYY / YYYY-MM / YYYY-MM-DD)
    q_from = request.args.get("from")
    q_to = request.args.get("to")
    state = request.args.get("state")  # optional

    if not q_from or not q_to:
        return jsonify({
            "error": "Query params 'from' and 'to' are required.",
            "example": "/api/car_growth?from=2018&to=2021&state=VIC"
        }), 400

    try:
        from_year = parse_year(q_from)
        to_year = parse_year(q_to)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    if from_year > to_year:
        return jsonify({"error": "'from' must be less than or equal to 'to'"}), 400

    data = fetch_car_growth(from_year, to_year, state)
    return jsonify({"count": len(data), "items": data}), 200
