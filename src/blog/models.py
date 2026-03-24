from datetime import datetime

class BlogPost:
    # In-memory storage for blog posts
    _posts = []
    
    def __init__(self, title, content):
        self.id = len(BlogPost._posts) + 1
        self.title = title
        self.content = content
        self.timestamp = datetime.now()

    def __repr__(self):
        return f"<BlogPost(id={self.id}, title={self.title}, timestamp={self.timestamp})>"
    
    @classmethod
    def query_all(cls):
        """Get all blog posts"""
        return cls._posts
    
    @classmethod
    def add_post(cls, title, content):
        """Add a new blog post"""
        post = cls(title, content)
        cls._posts.append(post)
        return post
    
    @classmethod
    def get_post(cls, post_id):
        """Get a specific blog post by ID"""
        for post in cls._posts:
            if post.id == post_id:
                return post
        return None

# Add some sample blog posts
BlogPost.add_post("Welcome to Ticket Scraper", "This is a simple ticket availability notification system built with Flask.")
BlogPost.add_post("How it Works", "The system continuously monitors ticket websites and alerts you when tickets become available.")
BlogPost.add_post("Getting Started", "Update the config.py with your ticket URL and enable auto-check to start monitoring!")