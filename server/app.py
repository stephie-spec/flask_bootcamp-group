from flask import Flask, jsonify
from flask_migrate import Migrate
from models import db, Cohort, Mentor, Student

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def index():
    return '<h1>Welcome to Bootcamp</h1>'

@app.route('/mentors/most-students', methods=['GET'])
def get_mentor_most_students():
    mentors = Mentor.query.all()
    
    max_students = 0
    mentor_with_most = None
    
    for mentor in mentors:
        student_count = len({cohort.student_id for cohort in mentor.cohorts})
        
        if student_count > max_students:
            max_students = student_count
            mentor_with_most = mentor
    
    return jsonify({
        'mentor': {
            'id': mentor_with_most.id,
            'name': mentor_with_most.name
        },
        'student_count': max_students
    })

if __name__ == '__main__':
    app.run(port=5555, debug=True)