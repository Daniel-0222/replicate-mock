"""Hidden environment support routes for browser testing."""
import json
import uuid
from flask import Blueprint, request, jsonify
from models import db, Creator, Model, Collection, Prediction, Version

env_bp = Blueprint('env', __name__, url_prefix='/env')


@env_bp.route('/reset', methods=['POST'])
def reset_database():
    """Reset database to seed state."""
    db.drop_all()
    db.create_all()
    from seed_data import seed_database
    seed_database()
    return jsonify({'status': 'ok', 'message': 'Database reset to seed state.'})


@env_bp.route('/state', methods=['GET'])
def get_state():
    """Return current state as JSON."""
    creators = Creator.query.all()
    models = Model.query.all()
    collections = Collection.query.all()
    predictions = Prediction.query.all()

    return jsonify({
        'creators': [
            {
                'id': c.id,
                'username': c.username,
                'display_name': c.display_name,
                'is_official': c.is_official,
                'model_count': len(c.models),
            }
            for c in creators
        ],
        'models': [
            {
                'id': m.id,
                'slug': m.slug,
                'name': m.name,
                'creator': m.creator.username,
                'category': m.category,
                'run_count': m.run_count,
                'status': m.status,
                'visibility': m.visibility,
            }
            for m in models
        ],
        'collections': [
            {
                'id': c.id,
                'slug': c.slug,
                'name': c.name,
                'model_count': len(c.models),
            }
            for c in collections
        ],
        'predictions': [
            {
                'id': p.id,
                'prediction_id': p.prediction_id,
                'model_id': p.model_id,
                'status': p.status,
                'source': p.source,
            }
            for p in predictions
        ],
        'counts': {
            'creators': len(creators),
            'models': len(models),
            'collections': len(collections),
            'predictions': len(predictions),
        }
    })


@env_bp.route('/login', methods=['POST'])
def mock_login():
    """Mock login - returns a session token."""
    data = request.get_json() or {}
    username = data.get('username', 'testuser')
    return jsonify({
        'status': 'ok',
        'user': {
            'username': username,
            'display_name': username.title(),
            'token': uuid.uuid4().hex,
        }
    })


@env_bp.route('/predict', methods=['POST'])
def create_prediction():
    """Create a mock prediction."""
    data = request.get_json() or {}
    model_id = data.get('model_id')
    input_data = data.get('input', {})

    if not model_id:
        return jsonify({'error': 'model_id is required'}), 400

    model = Model.query.get(model_id)
    if not model:
        return jsonify({'error': 'Model not found'}), 404

    import random
    prediction = Prediction(
        prediction_id=uuid.uuid4().hex[:12],
        model_id=model.id,
        status='succeeded',
        source='api',
        input_data=json.dumps(input_data),
        output_data='https://replicate.delivery/pbxt/mock-output.png',
        total_duration=round(random.uniform(1.0, 15.0), 2),
    )
    db.session.add(prediction)
    db.session.commit()

    return jsonify({
        'status': 'ok',
        'prediction': {
            'id': prediction.prediction_id,
            'model': f'{model.creator.username}/{model.slug}',
            'status': prediction.status,
            'input': input_data,
            'output': prediction.output_data,
            'total_duration': prediction.total_duration,
        }
    })
