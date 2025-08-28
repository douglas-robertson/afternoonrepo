from __future__ import annotations

import os
from datetime import datetime
from typing import Optional

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()


def create_app() -> Flask:
    app = Flask(__name__)
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL', f"sqlite:////{os.path.join(os.getcwd(), 'app.db')}"
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    register_routes(app)
    return app


class MoodEntry(db.Model):
    __tablename__ = 'mood_entries'
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    mood = db.Column(db.Integer, nullable=False)  # 1-10
    note = db.Column(db.Text, nullable=True)


class JournalEntry(db.Model):
    __tablename__ = 'journal_entries'
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)


def register_routes(app: Flask) -> None:
    @app.route('/')
    def home():
        recent_mood: Optional[MoodEntry] = (
            MoodEntry.query.order_by(MoodEntry.created_at.desc()).first()
        )
        return render_template('home.html', recent_mood=recent_mood)

    @app.route('/checkin', methods=['GET', 'POST'])
    def checkin():
        if request.method == 'POST':
            try:
                mood_value = int(request.form.get('mood', ''))
            except ValueError:
                flash('Please select a mood from 1 to 10.', 'error')
                return redirect(url_for('checkin'))
            note = request.form.get('note')
            mood_entry = MoodEntry(mood=mood_value, note=note)
            db.session.add(mood_entry)
            db.session.commit()
            flash('Mood check-in saved.', 'success')
            return redirect(url_for('insights'))
        return render_template('checkin.html')

    @app.route('/journal', methods=['GET', 'POST'])
    def journal():
        if request.method == 'POST':
            title = request.form.get('title', '').strip()
            content = request.form.get('content', '').strip()
            if not title or not content:
                flash('Title and content are required.', 'error')
                return redirect(url_for('journal'))
            entry = JournalEntry(title=title, content=content)
            db.session.add(entry)
            db.session.commit()
            flash('Journal entry saved.', 'success')
            return redirect(url_for('journal'))
        entries = JournalEntry.query.order_by(JournalEntry.created_at.desc()).all()
        return render_template('journal.html', entries=entries)

    @app.route('/exercises')
    def exercises():
        return render_template('exercises.html')

    @app.route('/resources')
    def resources():
        return render_template('resources.html')

    @app.route('/insights')
    def insights():
        entries = MoodEntry.query.order_by(MoodEntry.created_at.asc()).all()
        labels = [e.created_at.strftime('%b %d') for e in entries]
        values = [e.mood for e in entries]
        return render_template('insights.html', labels=labels, values=values)


app = create_app()


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))

