import json
import os
import shutil
from datetime import datetime

import markdown
from flask import Flask, abort, jsonify, render_template, send_from_directory


app = Flask(__name__)


def load_config():
    """Load the editable homepage profile configuration."""
    config_path = "config.json"
    default_config_path = os.path.join("default", "default_config.json")

    if os.path.exists(config_path):
        with open(config_path, "r", encoding="utf-8") as f:
            return json.load(f)

    if os.path.exists(default_config_path):
        shutil.copy2(default_config_path, config_path)
        with open(config_path, "r", encoding="utf-8") as f:
            copied_config = json.load(f)

        background_image = copied_config.get("background", {}).get("image")
        if background_image:
            source = os.path.join("default", background_image)
            if os.path.exists(source) and not os.path.exists(background_image):
                shutil.copy2(source, background_image)
        return copied_config

    fallback_config = {
        "dark_mode": "auto",
        "name": "Your Name",
        "initials": "YN",
        "email": "your.email@example.com",
        "bio": "Personal homepage",
        "introduction_file": "Introduction.md",
        "theme": {
            "primary_color": "#4A9BD6",
            "secondary_color": "#E24B4B",
            "dark_primary_color": "#8DD3FF",
            "dark_secondary_color": "#FF8A8A",
        },
        "background": {
            "image": "background.png",
            "blur": 1,
            "overlay_opacity": 0.28,
            "overlay_color": "#F7FBFF",
            "dark_overlay_color": "#07111F",
        },
        "contact": {},
    }

    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(fallback_config, f, indent=2, ensure_ascii=False)
    return fallback_config


config = load_config()


def markdown_file_to_html():
    introduction_file = config.get("introduction_file", "Introduction.md")
    if not os.path.exists(introduction_file):
        return "<p>Personal introduction coming soon.</p>"

    with open(introduction_file, "r", encoding="utf-8") as f:
        md_text = f.read()

    return markdown.markdown(
        md_text,
        extensions=["extra", "codehilite", "toc", "tables", "md_in_html"],
        extension_configs={
            "codehilite": {
                "css_class": "highlight",
                "linenums": False,
            }
        },
    )


def make_initials(name):
    configured = config.get("initials", "").strip()
    if configured:
        return configured[:4]

    clean_name = "".join(ch for ch in name if ch.strip())
    return clean_name[:2] if clean_name else "Me"


def get_profile_info():
    name = config.get("name", "Your Name")
    return {
        "avatar_url": config.get("avatar_url", ""),
        "initials": make_initials(name),
        "name": name,
        "email": config.get("email", ""),
        "bio": config.get("bio", ""),
        "role": config.get("role", ""),
        "location": config.get("location", ""),
        "affiliation": config.get("affiliation", ""),
        "stats": config.get("stats", []),
        "tech_stack": config.get("tags", []),
        "skills": config.get("skills", []),
        "activity_data": config.get(
            "activity_data",
            [35, 38, 42, 48, 52, 57, 55, 62, 68, 72, 70, 76],
        ),
        "projects": config.get("projects", []),
        "readme_content": markdown_file_to_html(),
    }


@app.route("/")
def index():
    profile = get_profile_info()
    background_image = config.get("background", {}).get("image", "background.jpg")
    possible_paths = [
        os.path.join(os.getcwd(), background_image),
        os.path.join(os.getcwd(), "static", background_image),
        os.path.join(os.getcwd(), "default", background_image),
    ]

    background_exists = False
    background_path = background_image

    for path in possible_paths:
        if os.path.exists(path):
            background_exists = True
            if os.path.basename(os.path.dirname(path)) == "static":
                background_path = f"static/{background_image}"
            elif os.path.basename(os.path.dirname(path)) == "default":
                background_path = f"default/{background_image}"
            break

    return render_template(
        "index.html",
        github_info=profile,
        config=config,
        now=datetime.now(),
        background_exists=background_exists,
        background_path=background_path,
    )


@app.route("/api/config")
def get_config():
    return jsonify(config)


@app.route("/<path:filename>")
def serve_root_file(filename):
    allowed_extensions = {
        ".jpg",
        ".jpeg",
        ".png",
        ".gif",
        ".svg",
        ".css",
        ".js",
        ".ico",
        ".webp",
    }
    file_ext = os.path.splitext(filename)[1].lower()

    if file_ext in allowed_extensions:
        if filename.startswith("default/"):
            return send_from_directory(os.getcwd(), filename)
        return send_from_directory(os.getcwd(), filename)

    abort(404)


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
