import os
from datetime import datetime, timezone
from bson import ObjectId
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, session, url_for
from pymongo import MongoClient, DESCENDING
from werkzeug.security import check_password_hash, generate_password_hash

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "dev-secret-key")

client = MongoClient(os.getenv("MONGO_URI", "mongodb://localhost:27017/"))
db = client[os.getenv("DB_NAME", "social_portal_db")]

users_col = db["users"]
posts_col = db["posts"]

users_col.create_index("username", unique=True)
posts_col.create_index([("created_at", DESCENDING)])


def current_user():
    uid = session.get("user_id")
    if not uid:
        return None
    return users_col.find_one({"_id": ObjectId(uid)})


@app.route("/")
def index():
    user = current_user()
    tag = request.args.get("tag", "").strip().lower()
    query = {"status": "published"}
    if tag:
        query["tags"] = tag

    posts = list(posts_col.find(query).sort("created_at", DESCENDING))
    return render_template("index.html", user=user, posts=posts, active_tag=tag)


@app.route("/auth", methods=["POST"])
def auth():
    mode = request.form.get("mode")
    username = request.form.get("username", "").strip().lower()
    password = request.form.get("password", "")

    if not username or not password:
        return redirect(url_for("index"))

    if mode == "register":
        if users_col.find_one({"username": username}):
            return redirect(url_for("index"))
        res = users_col.insert_one({
            "username": username,
            "password_hash": generate_password_hash(password),
            "bio": "",
            "created_at": datetime.now(timezone.utc),
        })
        session["user_id"] = str(res.inserted_id)
    elif mode == "login":
        doc = users_col.find_one({"username": username})
        if doc and check_password_hash(doc["password_hash"], password):
            session["user_id"] = str(doc["_id"])

    return redirect(url_for("index"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


@app.route("/posts", methods=["POST"])
def create_post():
    user = current_user()
    if not user:
        return redirect(url_for("index"))

    title = request.form.get("title", "").strip()
    content = request.form.get("content", "").strip()
    raw_tags = request.form.get("tags", "")
    tags = [t.strip().lower() for t in raw_tags.split(",") if t.strip()]

    if title and content:
        posts_col.insert_one({
            "author_id": user["_id"],
            "author_username": user["username"],
            "title": title,
            "content": content,
            "tags": tags,
            "status": "published",
            "likes": [],
            "comments": [],
            "created_at": datetime.now(timezone.utc),
        })
    return redirect(url_for("index"))


@app.route("/posts/<post_id>/like", methods=["POST"])
def toggle_like(post_id):
    user = current_user()
    if not user:
        return redirect(url_for("index"))

    post = posts_col.find_one({"_id": ObjectId(post_id)})
    if post:
        uid = user["_id"]
        op = "$pull" if uid in post.get("likes", []) else "$addToSet"
        posts_col.update_one({"_id": post["_id"]}, {op: {"likes": uid}})
    return redirect(url_for("index"))


@app.route("/posts/<post_id>/comment", methods=["POST"])
def add_comment(post_id):
    user = current_user()
    if not user:
        return redirect(url_for("index"))

    text = request.form.get("comment", "").strip()
    if text:
        posts_col.update_one(
            {"_id": ObjectId(post_id)},
            {"$push": {"comments": {
                "user": user["username"],
                "text": text,
                "created_at": datetime.now(timezone.utc),
            }}},
        )
    return redirect(url_for("index"))


@app.route("/posts/<post_id>/delete", methods=["POST"])
def delete_post(post_id):
    user = current_user()
    if user:
        posts_col.delete_one({"_id": ObjectId(post_id), "author_id": user["_id"]})
    return redirect(url_for("index"))


@app.route("/profile", methods=["GET", "POST"])
def profile():
    user = current_user()
    if not user:
        return redirect(url_for("index"))

    if request.method == "POST":
        bio = request.form.get("bio", "").strip()
        users_col.update_one({"_id": user["_id"]}, {"$set": {"bio": bio}})
        return redirect(url_for("profile"))

    my_posts = list(posts_col.find({"author_id": user["_id"]}).sort("created_at", DESCENDING))
    return render_template("profile.html", user=user, posts=my_posts)


if __name__ == "__main__":
    app.run(debug=True)
