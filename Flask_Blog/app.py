import json
from flask import request, Flask, render_template

app = Flask(__name__)


@app.route('/')
def index():
    with open('blog_posts.json', 'r', encoding='utf-8') as f:
        blog_posts = json.load(f)
    return render_template('index.html', posts=blog_posts)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        # We will fill this in the next step
        pass
    return render_template('add.html')

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)