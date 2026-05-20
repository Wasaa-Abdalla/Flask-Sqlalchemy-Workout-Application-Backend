from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from marshmallow import ValidationError
from models import db, Workout, Exercise, WorkoutExercise
from schemas import WorkoutSchema, ExerciseSchema, WorkoutExerciseSchema

# --- Flask App Setup ---
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///workouts.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

# --- Schemas ---
workout_schema = WorkoutSchema()
exercise_schema = ExerciseSchema()
workout_exercise_schema = WorkoutExerciseSchema()

# --- Endpoints ---

                    # --- CRUD for Workout ---
@app.route('/workouts', methods=['GET'])
def get_workouts():
    workouts = Workout.query.all()
    if workouts:
        return workout_schema.jsonify(workouts, many=True),200
    else:
        return jsonify({"Error" : "Workouts unavailable!"}),404

@app.route('workouts/<int:id>', methods=['GET'])
def get_workouts_by_Id(id):
    workout = Workout.query.filter_by(id=id).first()
    if workout:
        return workout_schema.jsonify(workout),200
    else:
        return jsonify({"Error" : "Workout does not exist!"}),404

@app.route('/workouts', methods=['POST'])
def create_workout():
    try:
        data = workout_schema.load(request.json)
        workout = Workout(**data)
        db.session.add(workout)
        db.session.commit()
        return workout_schema.jsonify(workout), 201
    except ValidationError as err:
        return jsonify(err.messages), 400
    
@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):
    workout = Workout.query.filter_by(id=id).first()

    if not workout:
        return jsonify({"error": f"Workout with id {id} not found"}), 404

    db.session.delete(workout)
    db.session.commit()

    return jsonify({"message": f"Workout with id {id} deleted successfully"}), 200

                    # --- CRUD for Exercise ---
@app.route('/exercises', methods=['GET'])
def get_exercises():
    exercises = Exercise.query.all()
    if exercises :
        return exercise_schema.jsonify(exercises, many=True)
    else:
        return jsonify({"Error" : "Exercises unavailable!"}),404
    
@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise_by_id(id):
    exercise = Exercise.query.filter_by(id=id).first()

    if not exercise:
        return jsonify({"error": f"Exercise with id {id} not found"}), 404

    return exercise_schema.jsonify(exercise)

@app.route('/exercises', methods=['POST'])
def create_exercise():
    try:
        data = exercise_schema.load(request.json)
        exercise = Exercise(**data)
        db.session.add(exercise)
        db.session.commit()
        return exercise_schema.jsonify(exercise), 201
    except ValidationError as err:
        return jsonify(err.messages), 400

@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):
    exercise = Exercise.query.filter_by(id=id).first()

    if not exercise:
        return jsonify({"error": f"Exercise with id {id} not found"}), 404

    db.session.delete(exercise)
    db.session.commit()

    return jsonify({"message": f"Exercise with id {id} deleted successfully"}), 200


@app.route('/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises', methods=['POST'])
def add_exercise_to_workout(workout_id, exercise_id):
    # Validate that workout and exercise exist
    workout = Workout.query.get(workout_id)
    exercise = Exercise.query.get(exercise_id)

    if not workout or not exercise:
        return jsonify({"error": "Workout or Exercise not found"}), 404

    try:
        # Load request data with schema validation
        data = workout_exercise_schema.load(request.json)

        # Create WorkoutExercise association
        workout_exercise = WorkoutExercise(
            workout_id=workout_id,
            exercise_id=exercise_id,
            sets=data.get("sets"),
            reps=data.get("reps"),
            duration_seconds=data.get("duration_seconds")
        )

        db.session.add(workout_exercise)
        db.session.commit()

        return workout_exercise_schema.jsonify(workout_exercise), 201

    except ValidationError as err:
        return jsonify(err.messages), 400


if __name__ == "__main__":
    app.run(debug=True)
