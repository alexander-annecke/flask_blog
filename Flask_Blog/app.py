import json
from flask import request, Flask, render_template, redirect, url_for

app = Flask(__name__)


@app.route('/')
def index():
    with open('blog_posts.json', 'r', encoding='utf-8') as f:
        blog_posts = json.load(f)
    return render_template('index.html', posts=blog_posts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        with open('blog_posts.json', 'r', encoding='utf-8') as f:
            blog_posts = json.load(f)
        new_id = max((p['id'] for p in blog_posts), default=0) + 1
        blog_posts.append({
            'id': new_id,
            'title': request.form['title'],
            'author': request.form['author'],
            'content': request.form['content'],
        })
        with open('blog_posts.json', 'w', encoding='utf-8') as f:
            json.dump(blog_posts, f, ensure_ascii=False, indent=2)
        return redirect(url_for('index'))

    return render_template('add.html')

@app.route('/delete/<int:post_id>')
def delete(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as f:
        blog_posts = json.load(f)
    blog_posts = [p for p in blog_posts if p['id'] != post_id]
    with open('blog_posts.json', 'w', encoding='utf-8') as f:
        json.dump(blog_posts, f, ensure_ascii=False, indent=2)
    return redirect(url_for('index'))


def fetch_post_by_id(post_id):
    with open('blog_posts.json', 'r', encoding='utf-8') as f:
        blog_posts = json.load(f)
    return next((p for p in blog_posts if p['id'] == post_id), None)


@app.route('/update/<int:post_id>', methods=['GET', 'POST'])
def update(post_id):
    post = fetch_post_by_id(post_id)
    if post is None:
        return "Post not found", 404

    if request.method == 'POST':
        with open('blog_posts.json', 'r', encoding='utf-8') as f:
            blog_posts = json.load(f)
        for p in blog_posts:
            if p['id'] == post_id:
                p['title'] = request.form['title']
                p['author'] = request.form['author']
                p['content'] = request.form['content']
                break
        with open('blog_posts.json', 'w', encoding='utf-8') as f:
            json.dump(blog_posts, f, ensure_ascii=False, indent=2)
        return redirect(url_for('index'))

    return render_template('update.html', post=post)

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)