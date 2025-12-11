from flask import Flask, request, jsonify
from flask_cors import CORS
from notes.manager import NoteManager
from notes.factory import NoteFactory

# Main app serves the frontend and standard API
app = Flask(__name__, static_folder='frontend', static_url_path='')
# enable CORS for the public API route only
CORS(app, resources={r"/public/api/*": {"origins": "*"}})

note_manager = NoteManager()

# Simple API key for the public endpoint. If empty, public endpoint is open.
# Change this value or set via environment in future improvements.
PUBLIC_API_KEY = 'ioh73UG5JULOL278'


@app.route('/')
def index():
    return app.send_static_file('index.html')


@app.route('/api/notes', methods=['GET'])
def list_notes():
    notes = note_manager.list_notes()
    return jsonify([n.to_dict() for n in notes])


@app.route('/api/notes', methods=['POST'])
def create_note():
    data = request.get_json() or {}
    note_type = data.get('type', 'TextNote')
    title = data.get('title', '')
    content = data.get('content', '')
    # If content came as JSON object/array, pass it through; otherwise use string
    note = NoteFactory.create_note(note_type, title, content)
    note_manager.add_note(note)
    return jsonify(note.to_dict()), 201


@app.route('/api/notes/<int:note_id>', methods=['PUT'])
def update_note_api(note_id):
    data = request.get_json() or {}
    title = data.get('title')
    content = data.get('content')
    updated = note_manager.update_note(note_id, title=title, content=content)
    if not updated:
        return jsonify({'error': 'note not found'}), 404
    return jsonify(updated.to_dict()), 200


@app.route('/api/notes/<int:note_id>', methods=['DELETE'])
def delete_note_api(note_id):
    """Delete a note. Returns 204 on success or 404 if not found."""
    deleted = note_manager.delete_note(note_id)
    if not deleted:
        return jsonify({'error': 'note not found'}), 404
    return ('', 204)


@app.route('/public/api/notes', methods=['GET'])
def public_list_notes():
    """Public read-only API for external apps. Returns current notes.

    This endpoint is CORS-enabled to allow browser-based clients from
    different origins to fetch notes. It intentionally has no POST/PUT
    methods to keep it read-only.
    """
    # If a PUBLIC_API_KEY is configured (non-empty), enforce it.
    if PUBLIC_API_KEY:
        # Allow header `X-API-Key` or query param `api_key`
        key = request.headers.get('X-API-Key') or request.args.get('api_key')
        if key != PUBLIC_API_KEY:
            return jsonify({'error': 'invalid or missing api key'}), 401

    notes = note_manager.list_notes()
    return jsonify([n.to_dict() for n in notes])


if __name__ == '__main__':
    app.run(debug=True)
