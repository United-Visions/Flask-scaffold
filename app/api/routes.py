from flask import jsonify, request
from app.api import api_bp

@api_bp.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'message': 'API is running'
    })

@api_bp.route('/data', methods=['GET'])
def get_data():
    """Get sample data"""
    data = {
        'items': [
            {'id': 1, 'name': 'Item 1'},
            {'id': 2, 'name': 'Item 2'},
            {'id': 3, 'name': 'Item 3'}
        ]
    }
    return jsonify(data)

@api_bp.route('/data', methods=['POST'])
def create_data():
    """Create new data"""
    data = request.get_json()
    return jsonify({
        'message': 'Data created successfully',
        'data': data
    }), 201
