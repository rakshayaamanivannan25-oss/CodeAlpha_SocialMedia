function followUser(btn) {
    if (btn.innerText === "Follow") {
        btn.innerText = "Following";
        btn.style.background = "green";
        alert("You are now following @rakshayaa!");
    } else {
        btn.innerText = "Follow";
        btn.style.background = "#1877f2";
    }
}

function likePost(btn) {
    let span = btn.querySelector("span");
    let count = parseInt(span.innerText);
    if (btn.style.background === "red") {
        btn.style.background = "#1877f2";
        span.innerText = count - 1;
    } else {
        btn.style.background = "red";
        span.innerText = count + 1;
    }
}

function addPost() {
    let input = document.getElementById("postInput");
    let text = input.value;
    if (text === "") {
        alert("Please write something!");
        return;
    }
    let postsDiv = document.getElementById("posts");
    let newPost = document.createElement("div");
    newPost.className = "post";
    newPost.innerHTML = `
        <h4>@rakshayaa</h4>
        <p>${text}</p>
        <div class="actions">
            <button onclick="likePost(this)">❤️ Like (<span>0</span>)</button>
            <button onclick="showComments(this)">💬 Comment</button>
        </div>
        <div class="comments"></div>
        <input type="text" class="comment-input" placeholder="Write a comment..." onkeypress="addComment(event, this)">
    `;
    postsDiv.prepend(newPost);
    input.value = "";
    alert("Post added successfully!");
}

function addComment(event, input) {
    if (event.key === "Enter") {
        let text = input.value;
        if (text === "") return;
        let post = input.parentElement;
        let commentsDiv = post.querySelector(".comments");
        let p = document.createElement("p");
        p.innerText = "@you: " + text;
        commentsDiv.appendChild(p);
        input.value = "";
    }
}

function showComments(btn) {
    alert("Write your comment below and press Enter!");
}

// Load posts from backend
fetch("http://127.0.0.1:5000/api/posts")
    .then(res => res.json())
    .then(data => console.log("Posts from backend:", data))
    .catch(err => console.log("Backend not running yet"));