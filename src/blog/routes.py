from flask import Blueprint, render_template
from .models import BlogPost

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/blog')
def get_blog_posts():
    posts = BlogPost.query_all()
    return render_template('blog.html', posts=posts)