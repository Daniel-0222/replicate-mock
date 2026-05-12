import os
import json
from flask import Flask, render_template, request, redirect, url_for, abort, jsonify
from models import db, Creator, Model, Collection, Prediction, Version
from env_support import env_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///replicate.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'replicate-mock-secret-key'

db.init_app(app)
app.register_blueprint(env_bp)

ITEMS_PER_PAGE = 12


# ── Template filters ─────────────────────────────────────────

@app.template_filter('fromjson')
def fromjson_filter(s):
    try:
        return json.loads(s) if s else {}
    except (json.JSONDecodeError, TypeError):
        return {}


@app.template_filter('tojson_pretty')
def tojson_pretty_filter(obj):
    return json.dumps(obj, indent=2) if obj else '{}'


# ── Routes ───────────────────────────────────────────────────

@app.route('/')
def index():
    featured_models = Model.query.order_by(Model.run_count.desc()).limit(6).all()
    return render_template('index.html', featured_models=featured_models)


@app.route('/explore')
def explore():
    latest_model = Model.query.order_by(Model.updated_at.desc()).first()
    featured_models = Model.query.order_by(Model.run_count.desc()).limit(8).all()
    collections = Collection.query.all()
    return render_template('explore.html',
                           latest_model=latest_model,
                           featured_models=featured_models,
                           collections=collections)


@app.route('/collections')
def collections_list():
    collections = Collection.query.all()
    return render_template('collections.html', collections=collections)


@app.route('/collections/<slug>')
def collection_detail(slug):
    collection = Collection.query.filter_by(slug=slug).first_or_404()
    return render_template('collection.html', collection=collection)


@app.route('/pricing')
def pricing():
    popular_models = Model.query.order_by(Model.run_count.desc()).limit(10).all()
    return render_template('pricing.html', models=popular_models)


@app.route('/search')
def search():
    query = request.args.get('q', '').strip()
    page = request.args.get('page', 1, type=int)
    if query:
        results = Model.query.filter(
            db.or_(
                Model.name.ilike(f'%{query}%'),
                Model.description.ilike(f'%{query}%'),
                Model.category.ilike(f'%{query}%'),
            )
        ).order_by(Model.run_count.desc())
    else:
        results = Model.query.order_by(Model.run_count.desc())
    pagination = results.paginate(page=page, per_page=ITEMS_PER_PAGE, error_out=False)
    return render_template('search.html', query=query, pagination=pagination)


# ── Dynamic routes: must be last ─────────────────────────────

@app.route('/<username>')
def creator_profile(username):
    creator = Creator.query.filter_by(username=username).first_or_404()
    page = request.args.get('page', 1, type=int)
    models_paginated = Model.query.filter_by(creator_id=creator.id)\
        .order_by(Model.run_count.desc())\
        .paginate(page=page, per_page=ITEMS_PER_PAGE, error_out=False)
    return render_template('creator.html', creator=creator, pagination=models_paginated)


@app.route('/<username>/<model_slug>')
def model_detail(username, model_slug):
    creator = Creator.query.filter_by(username=username).first_or_404()
    model = Model.query.filter_by(creator_id=creator.id, slug=model_slug).first_or_404()
    tab = request.args.get('tab', 'playground')
    predictions = Prediction.query.filter_by(model_id=model.id)\
        .order_by(Prediction.created_at.desc()).limit(20).all()
    return render_template('model.html', model=model, creator=creator,
                           tab=tab, predictions=predictions)


@app.route('/<username>/<model_slug>/api')
def model_api(username, model_slug):
    creator = Creator.query.filter_by(username=username).first_or_404()
    model = Model.query.filter_by(creator_id=creator.id, slug=model_slug).first_or_404()
    predictions = Prediction.query.filter_by(model_id=model.id)\
        .order_by(Prediction.created_at.desc()).limit(20).all()
    return render_template('model.html', model=model, creator=creator,
                           tab='api', predictions=predictions)


@app.route('/<username>/<model_slug>/examples')
def model_examples(username, model_slug):
    creator = Creator.query.filter_by(username=username).first_or_404()
    model = Model.query.filter_by(creator_id=creator.id, slug=model_slug).first_or_404()
    predictions = Prediction.query.filter_by(model_id=model.id)\
        .order_by(Prediction.created_at.desc()).limit(20).all()
    return render_template('model.html', model=model, creator=creator,
                           tab='examples', predictions=predictions)


# ── Init DB and seed ─────────────────────────────────────────

def init_db():
    db_path = os.path.join(os.path.dirname(__file__), 'instance', 'replicate.db')
    if not os.path.exists(db_path):
        with app.app_context():
            db.create_all()
            # Only seed if empty
            if Creator.query.count() == 0:
                from seed_data import seed_database
                seed_database()
                print("Database seeded successfully.")
            else:
                print("Database already contains data.")
    else:
        # Check if tables are populated
        with app.app_context():
            try:
                if Creator.query.count() == 0:
                    from seed_data import seed_database
                    seed_database()
                    print("Database seeded successfully.")
            except Exception:
                db.create_all()
                from seed_data import seed_database
                seed_database()
                print("Database created and seeded.")


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        if Creator.query.count() == 0:
            from seed_data import seed_database
            seed_database()
    app.run(debug=True, host='0.0.0.0', port=5000)
