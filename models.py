from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timedelta
import random

db = SQLAlchemy()

# Association table for collections <-> models
collection_models = db.Table(
    'collection_models',
    db.Column('collection_id', db.Integer, db.ForeignKey('collection.id'), primary_key=True),
    db.Column('model_id', db.Integer, db.ForeignKey('model.id'), primary_key=True),
    db.Column('is_featured', db.Boolean, default=False)
)


class Creator(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    display_name = db.Column(db.String(200), nullable=False)
    avatar_url = db.Column(db.String(500), default='')
    bio = db.Column(db.Text, default='')
    github_url = db.Column(db.String(500), default='')
    website_url = db.Column(db.String(500), default='')
    is_official = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    models = db.relationship('Model', backref='creator', lazy=True)

    def __repr__(self):
        return f'<Creator {self.username}>'


class Model(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default='')
    readme = db.Column(db.Text, default='')
    cover_image_url = db.Column(db.String(500), default='')
    creator_id = db.Column(db.Integer, db.ForeignKey('creator.id'), nullable=False)
    category = db.Column(db.String(100), default='')
    visibility = db.Column(db.String(20), default='public')
    status = db.Column(db.String(20), default='warm')  # warm, cold
    run_count = db.Column(db.Integer, default=0)
    price_text = db.Column(db.String(100), default='')
    price_per_unit = db.Column(db.Float, default=0.0)
    is_official = db.Column(db.Boolean, default=False)
    allows_commercial_use = db.Column(db.Boolean, default=True)
    requires_training = db.Column(db.Boolean, default=False)
    hardware = db.Column(db.String(100), default='Nvidia A40 GPU')
    latest_version = db.Column(db.String(100), default='')
    input_schema = db.Column(db.Text, default='{}')  # JSON string
    output_type = db.Column(db.String(50), default='image')  # image, text, audio, video
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)

    collections = db.relationship('Collection', secondary=collection_models, back_populates='models')
    predictions = db.relationship('Prediction', backref='model', lazy=True)
    versions = db.relationship('Version', backref='model', lazy=True)

    @property
    def url(self):
        return f'/{self.creator.username}/{self.slug}'

    @property
    def run_count_display(self):
        count = self.run_count
        if count >= 1_000_000:
            val = count / 1_000_000
            return f'{val:.1f}M runs' if val < 100 else f'{int(val)}M runs'
        elif count >= 1_000:
            val = count / 1_000
            return f'{val:.0f}k runs' if val >= 10 else f'{val:.1f}k runs'
        return f'{count} runs'

    @property
    def updated_ago(self):
        diff = datetime.utcnow() - self.updated_at
        days = diff.days
        if days == 0:
            hours = diff.seconds // 3600
            if hours == 0:
                return 'just now'
            return f'{hours} hours ago'
        elif days == 1:
            return 'yesterday'
        elif days < 7:
            return f'{days} days ago'
        elif days < 30:
            weeks = days // 7
            return f'{weeks} week{"s" if weeks > 1 else ""} ago'
        elif days < 365:
            months = days // 30
            return f'{months} month{"s" if months > 1 else ""} ago'
        else:
            years = days // 365
            return f'{years} year{"s" if years > 1 else ""} ago'

    def __repr__(self):
        return f'<Model {self.slug}>'


class Collection(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    slug = db.Column(db.String(200), unique=True, nullable=False)
    description = db.Column(db.Text, default='')
    editorial_content = db.Column(db.Text, default='')
    cover_image_url = db.Column(db.String(500), default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    models = db.relationship('Model', secondary=collection_models, back_populates='collections')

    def __repr__(self):
        return f'<Collection {self.slug}>'


class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    prediction_id = db.Column(db.String(100), unique=True, nullable=False)
    model_id = db.Column(db.Integer, db.ForeignKey('model.id'), nullable=False)
    status = db.Column(db.String(20), default='succeeded')  # succeeded, failed, processing
    source = db.Column(db.String(50), default='api')  # api, web
    input_data = db.Column(db.Text, default='{}')  # JSON string
    output_data = db.Column(db.Text, default='')
    total_duration = db.Column(db.Float, default=0.0)  # seconds
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    @property
    def duration_display(self):
        if self.total_duration < 1:
            return f'{int(self.total_duration * 1000)}ms'
        elif self.total_duration < 60:
            return f'{self.total_duration:.1f}s'
        else:
            minutes = int(self.total_duration // 60)
            secs = self.total_duration % 60
            return f'{minutes}m {secs:.1f}s'

    @property
    def status_class(self):
        return {
            'succeeded': 'status-succeeded',
            'failed': 'status-failed',
            'processing': 'status-processing'
        }.get(self.status, '')

    def __repr__(self):
        return f'<Prediction {self.prediction_id}>'


class Version(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    version_id = db.Column(db.String(100), unique=True, nullable=False)
    model_id = db.Column(db.Integer, db.ForeignKey('model.id'), nullable=False)
    docker_image = db.Column(db.String(500), default='')
    openapi_schema = db.Column(db.Text, default='{}')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Version {self.version_id}>'
