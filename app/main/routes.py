from flask import render_template, jsonify
from app.main import main_bp

@main_bp.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@main_bp.route('/about')
def about():
    """About page"""
    return render_template('about.html')

@main_bp.errorhandler(404)
def not_found(error):
    """404 error handler"""
    return render_template('404.html'), 404
