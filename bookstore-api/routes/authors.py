
from flask import Blueprint, request, jsonify
from bookstore_api.models.author import Author

authors_bp = Blueprint('authors', __name__)

@authors_bp.route('/authors', methods=['GET'])
def get_authors():
    authors = Author.query.all()
    return jsonify([author.to_dict() for author in authors])

@authors_bp.route('/authors/<int:author_id>', methods=['GET'])
def get_author(author_id):
    author = Author.query.get_or_404(author_id)
    return jsonify(author.to_dict())

@authors_bp.route('/authors', methods=['POST'])
def create_author():
    data = request.get_json()
    new_author = Author(name=data['name'], email=data['email'])
    db.session.add(new_author)
    db.session.commit()
    return jsonify({'message': 'Author created successfully'}), 201

@authors_bp.route('/authors/<int:author_id>', methods=['PUT'])
def update_author(author_id):
    author = Author.query.get_or_404(author_id)
    data = request.get_json()
    if data.get('name'):
        author.name = data['name']
    if data.get('email'):
        author.email = data['email']
    db.session.commit()
    return jsonify({'message': 'Author updated successfully'})

@authors_bp.route('/authors/<int:author_id>', methods=['DELETE'])
def delete_author(author_id):
    author = Author.query.get_or_404(author_id)
    db.session.delete(author)
    db.session.commit()
    return jsonify({'message': 'Author deleted successfully'})
