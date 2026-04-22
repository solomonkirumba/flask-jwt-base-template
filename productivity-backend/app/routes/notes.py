from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models.note import Note
from app.schemas.schemas import NoteSchema

notes_bp = Blueprint('notes', __name__)
note_schema = NoteSchema()
notes_schema = NoteSchema(many=True)

@notes_bp.route('/', methods=['GET'])
@jwt_required()
def get_notes():
    user_id = get_jwt_identity()
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    per_page = min(per_page, 50)

    category = request.args.get('category')
    mood = request.args.get('mood')
    is_archived = request.args.get('is_archived')

    query = Note.query.filter_by(user_id=user_id)
    if category:
        query = query.filter_by(category=category)
    if mood:
        query = query.filter_by(mood=mood)
    if is_archived is not None:
        query = query.filter_by(is_archived=is_archived.lower() == 'true')

    paginated = query.order_by(Note.created_at.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )

    return jsonify({
        'notes': notes_schema.dump(paginated.items),
        'total': paginated.total,
        'page': page,
        'per_page': per_page,
        'pages': paginated.pages,
        'has_next': paginated.has_next,
        'has_prev': paginated.has_prev
    }), 200

@notes_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def get_note(id):
    user_id = get_jwt_identity()
    note = Note.query.filter_by(id=id, user_id=user_id).first()
    if not note:
        return jsonify({'error': 'Note not found'}), 404
    return jsonify(note_schema.dump(note)), 200

@notes_bp.route('/', methods=['POST'])
@jwt_required()
def create_note():
    user_id = get_jwt_identity()
    data = request.get_json()
    errors = note_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400

    note = Note(
        title=data['title'],
        content=data['content'],
        category=data.get('category', 'general'),
        mood=data.get('mood', 'neutral'),
        is_archived=data.get('is_archived', False),
        user_id=user_id
    )
    db.session.add(note)
    db.session.commit()
    return jsonify(note_schema.dump(note)), 201

@notes_bp.route('/<int:id>', methods=['PUT', 'PATCH'])
@jwt_required()
def update_note(id):
    user_id = get_jwt_identity()
    note = Note.query.filter_by(id=id, user_id=user_id).first()
    if not note:
        return jsonify({'error': 'Note not found'}), 404

    data = request.get_json()
    if 'title' in data:
        note.title = data['title']
    if 'content' in data:
        note.content = data['content']
    if 'category' in data:
        note.category = data['category']
    if 'mood' in data:
        note.mood = data['mood']
    if 'is_archived' in data:
        note.is_archived = data['is_archived']

    db.session.commit()
    return jsonify(note_schema.dump(note)), 200

@notes_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_note(id):
    user_id = get_jwt_identity()
    note = Note.query.filter_by(id=id, user_id=user_id).first()
    if not note:
        return jsonify({'error': 'Note not found'}), 404
    db.session.delete(note)
    db.session.commit()
    return jsonify({'message': 'Note deleted successfully'}), 200