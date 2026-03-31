import os
from flask import Blueprint, request, jsonify
from depth.stereo import generate_depth_map
import config

depth_bp = Blueprint("depth", __name__)

os.makedirs(config.UPLOAD_DIR, exist_ok=True)


@depth_bp.route("/depth", methods=["POST"])
def get_depth():

    if "left" not in request.files or "right" not in request.files:
        return jsonify({"error": "Both images are required"}), 400

    left = request.files["left"]
    right = request.files["right"]

    left_path = os.path.join(config.UPLOAD_DIR, left.filename)
    right_path = os.path.join(config.UPLOAD_DIR, right.filename)

    left.save(left_path)
    right.save(right_path)

    try:
        output = generate_depth_map(left_path, right_path)

        return jsonify({
            "status": "success",
            "output": output
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
