from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

users = [
    {"id": 1, "username": "rakshayaa", "bio": "Full Stack Developer | Chennai", "followers": 120},
    {"id": 2, "username": "codealpha", "bio": "Learn & Build", "followers": 5000}
]

posts = [
    {"id": 1, "username": "rakshayaa", "content": "My first project Task 1 completed! #CodeAlpha", "likes": 15, "comments": ["Congrats!", "Super!"]},
    {"id": 2, "username": "codealpha", "content": "Welcome to ConnectHub! Start sharing now", "likes": 50, "comments": ["Thank you!"]}
]

@app.route("/")
def home():
    return "ConnectHub Backend is Running!"

@app.route("/api/users", methods=["GET"])
def get_users():
    return jsonify(users)

@app.route("/api/posts", methods=["GET"])
def get_posts():
    return jsonify(posts)

@app.route("/api/posts", methods=["POST"])
def create_post():
    data = request.json
    new_post = {
        "id": len(posts) + 1,
        "username": data.get("username", "rakshayaa"),
        "content": data.get("content", ""),
        "likes": 0,
        "comments": []
    }
    posts.append(new_post)
    return jsonify({"message": "Post Created Successfully!", "post": new_post})

@app.route("/api/posts/<int:post_id>/like", methods=["POST"])
def like_post(post_id):
    for post in posts:
        if post["id"] == post_id:
            post["likes"] += 1
            return jsonify({"message": "Post Liked!", "likes": post["likes"]})
    return jsonify({"message": "Post not found!"}), 404

@app.route("/api/posts/<int:post_id>/comment", methods=["POST"])
def add_comment(post_id):
    data = request.json
    for post in posts:
        if post["id"] == post_id:
            post["comments"].append(data.get("comment", ""))
            return jsonify({"message": "Comment Added!", "post": post})
    return jsonify({"message": "Post not found!"}), 404

@app.route("/api/follow/<int:user_id>", methods=["POST"])
def follow_user(user_id):
    for user in users:
        if user["id"] == user_id:
            user["followers"] += 1
            return jsonify({"message": f"You are now following {user['username']}!", "followers": user["followers"]})
    return jsonify({"message": "User not found!"}), 404

if __name__ == "__main__":
    app.run(debug=True)