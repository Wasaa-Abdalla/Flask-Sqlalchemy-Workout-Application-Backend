from app import app, db
from models import Workout, Exercise, WorkoutExercise
import datetime

with app.app_context():
    # Drop and recreate tables
    db.drop_all()
    db.create_all()

    # Workouts
    w1 = Workout(date=datetime.date(2026, 5, 20), duration_minutes=45, notes="Morning strength training")
    w2 = Workout(date=datetime.date(2026, 5, 21), duration_minutes=30, notes="Cardio session")

    # Exercises
    e1 = Exercise(name="Push Ups", category="strength", equipment_needed=False)
    e2 = Exercise(name="Running", category="cardio", equipment_needed=True)
    e3 = Exercise(name="Yoga Stretch", category="flexibility", equipment_needed=False)

    db.session.add_all([w1, w2, e1, e2, e3])
    db.session.commit()

    # WorkoutExercises (associations)
    we1 = WorkoutExercise(workout_id=w1.id, exercise_id=e1.id, sets=3, reps=15)
    we2 = WorkoutExercise(workout_id=w2.id, exercise_id=e2.id, duration_seconds=1800)

    db.session.add_all([we1, we2])
    db.session.commit()

    print("🌱 Database seeded successfully!")
