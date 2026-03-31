import argparse
from flask import Flask
from routes.depth_routes import depth_bp
from depth.stereo import generate_depth_map


def create_app():
    app = Flask(__name__)
    app.register_blueprint(depth_bp)
    return app


def run_cli(left, right):
    output = generate_depth_map(left, right)
    print(f"Depth map saved at: {output}")


if __name__ == "__main__":

    parser = argparse.ArgumentParser(description="Stereo Depth App")
    parser.add_argument("--mode", choices=["api", "cli"], required=True)
    parser.add_argument("--left", help="Left image path")
    parser.add_argument("--right", help="Right image path")

    args = parser.parse_args()

    if args.mode == "api":
        app = create_app()
        app.run(host="0.0.0.0", port=5000, debug=True)

    elif args.mode == "cli":
        if not args.left or not args.right:
            print("Provide both --left and --right images")
        else:
            run_cli(args.left, args.right)
