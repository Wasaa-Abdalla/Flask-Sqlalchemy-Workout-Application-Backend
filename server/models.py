from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.orm import validates

db = SQLAlchemy()

class Workout(db.Model):
    __tablename__ = 'workouts'
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer,nullable=False)
    notes = db.Column(db.Text)

    exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade="all, delete-orphan")

@validates("duration_minutes")
def validate_duration_minutes(self, key, value):

    if not isinstance(value, int):
        raise ValueError("Duration must be an integer")

    if value <= 0:
        raise ValueError("Duration must be greater than zero")

    return value

class Exercise(db.Model):
    __tablename__ = 'exercises'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(50), nullable=False)
    equipment_needed = db.Column(db.Boolean(50), nullable=False)

    workout_links = db.relationship('WorkoutExercise', back_populates='exercise')

    @validates('category')
    def validate_category(self, key, value):
        if value not in ['strength', 'cardio', 'flexibility']:
            raise ValueError("Exercise type must be strength, cardio, or flexibility")
        return value

class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    sets = db.Column(db.Integer, nullable=True)
    reps = db.Column(db.Integer, nullable=True)
    duration_seconds = db.Column(db.Integer, nullable=True)

    workout = db.relationship('Workout', back_populates='exercises')
    exercise = db.relationship('Exercise', back_populates='workout_links')

    __table_args__ = (
        UniqueConstraint('workout_id', 'exercise_id', name='unique_workout_exercise'),
        CheckConstraint('sets >= 0', name='check_sets_non_negative'),
        CheckConstraint('reps >= 0', name='check_reps_non_negative'),
        CheckConstraint('duration_seconds >= 0', name='check_duration_non_negative'),
    )
