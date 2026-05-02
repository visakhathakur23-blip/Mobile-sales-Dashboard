from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
# Secret key needed for sessions and flashing messages
app.secret_key = 'next_gen_exam_secret_key'

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if password.endswith('_@tech'):
            session['userType'] = 'admin'
            session['username'] = username
            return redirect(url_for('admin_dashboard'))
        elif password.endswith('_@stud'):
            session['userType'] = 'student'
            session['username'] = username
            return redirect(url_for('student_dashboard'))
        else:
            flash('Invalid password or format. Must end with _@tech or _@stud.')
            return render_template('login.html')
            
    # Automatically redirect if already logged in
    if 'userType' in session:
        if session['userType'] == 'admin':
            return redirect(url_for('admin_dashboard'))
        elif session['userType'] == 'student':
            return redirect(url_for('student_dashboard'))

    return render_template('login.html')

@app.route('/admin_dashboard')
def admin_dashboard():
    if session.get('userType') != 'admin':
        return redirect(url_for('login'))
    return render_template('admin_dashboard.html', username=session.get('username'))

@app.route('/student_dashboard')
def student_dashboard():
    if session.get('userType') != 'student':
        return redirect(url_for('login'))
    return render_template('student_dashboard.html', username=session.get('username'))


@app.route('/prepare_paper')
def prepare_paper():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('prepare_paper.html', username=session.get('username'))

@app.route('/upload_material')
def upload_material():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('upload_material.html', username=session.get('username'))


student_answers = {
    "anjali": { "id": "anjali", "name": "Anjali Sharma", "subject": "Mathematics", "time": "2 Hours Ago", "score": None },
    "rahul": { "id": "rahul", "name": "Rahul Verma", "subject": "Physics", "time": "Yesterday", "score": 85 }
}

@app.route('/update_score', methods=['POST'])
def update_score():
    if session.get('userType') != 'admin': return {"status": "unauthorized"}
    import json
    data = request.json
    student_id = data.get('student_id')
    score = data.get('score')
    
    if student_id in student_answers:
        student_answers[student_id]['score'] = score
        
    return {"status": "success"}

@app.route('/check_answers')
def check_answers():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('check_answers.html', username=session.get('username'), answers=student_answers.values())


@app.route('/question_paper')
def question_paper():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    return render_template('question_paper.html', username=session.get('username'))

@app.route('/preparation')
def preparation():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    return render_template('preparation.html', username=session.get('username'))

@app.route('/exam_result')
def exam_result():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    
    results = [
        {"subject": "Computer Science", "type": "Midterm", "earned": 92, "total": 100, "grade": "A+"},
        {"subject": "Mathematics", "type": "Midterm", "earned": 85, "total": 100, "grade": "A"},
        {"subject": "Physics", "type": "Quiz 1", "earned": 20, "total": 25, "grade": "A"}
    ]
    
    total_earned = sum(r['earned'] for r in results)
    total_max = sum(r['total'] for r in results)
    overall_percentage = int((total_earned / total_max) * 100) if total_max > 0 else 0
    
    return render_template('exam_result.html', username=session.get('username'), results=results, overall=overall_percentage)

@app.route('/upcoming_exams')
def upcoming_exams():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    
    exams = [
        {"subject": "Physics", "title": "Final Examination", "location": "Hall A / Online Portal", "date": "15 May 2026", "time": "10:00 AM - 01:00 PM", "color": "var(--primary)"},
        {"subject": "Chemistry", "title": "Final Examination", "location": "Hall B / Online Portal", "date": "18 May 2026", "time": "10:00 AM - 12:30 PM", "color": "#10b981"},
        {"subject": "Mathematics", "title": "Midterm", "location": "Virtual Portal", "date": "22 May 2026", "time": "09:00 AM - 11:00 AM", "color": "#f59e0b"}
    ]
    
    return render_template('upcoming_exams.html', username=session.get('username'), exams=exams)



students_db = {
    "ST-1025": {"id": "ST-1025", "name": "Anjali Sharma", "email": "anjali.s_@stud", "status": "Active"},
    "ST-1026": {"id": "ST-1026", "name": "Rahul Verma", "email": "rahul.v_@stud", "status": "Suspended"}
}

@app.route('/api/add_student', methods=['POST'])
def add_student():
    if session.get('userType') != 'admin': return {"status": "unauthorized"}
    data = request.json
    students_db[data.get('id')] = data
    return {"status": "success"}

@app.route('/api/edit_student', methods=['POST'])
def edit_student():
    if session.get('userType') != 'admin': return {"status": "unauthorized"}
    data = request.json
    s_id = data.get('id')
    if s_id in students_db:
        students_db[s_id]['name'] = data.get('name')
        students_db[s_id]['status'] = data.get('status')
    return {"status": "success"}

@app.route('/api/delete_student', methods=['POST'])
def delete_student():
    if session.get('userType') != 'admin': return {"status": "unauthorized"}
    s_id = request.json.get('id')
    if s_id in students_db:
        del students_db[s_id]
    return {"status": "success"}

@app.route('/manage_students')
def manage_students():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('manage_students.html', username=session.get('username'), students=students_db.values())


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True, port=5000)
