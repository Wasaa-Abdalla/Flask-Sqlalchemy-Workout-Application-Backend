from marshmallow import Schema, fields, validate

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    exercise_id = fields.Int(required=True)
    sets = fields.Int(validate=validate.Range(min=0))
    reps = fields.Int(validate=validate.Range(min=0))
    duration_seconds = fields.Int(validate=validate.Range(min=0))
    # Nested details
    exercise = fields.Nested(lambda: ExerciseSchema(only=("id", "name", "category", "equipment_needed")))
    workout = fields.Nested(lambda: WorkoutSchema(only=("id", "date", "duration_minutes", "notes")))

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1))
    notes = fields.Str()
    # Nested exercises
    exercises = fields.List(fields.Nested(WorkoutExerciseSchema))

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=2))
    category = fields.Str(required=True, validate=validate.OneOf(["strength", "cardio", "flexibility"]))
    equipment_needed = fields.Bool(required=True)
    # Nested workouts
    workout_links = fields.List(fields.Nested(WorkoutExerciseSchema))
