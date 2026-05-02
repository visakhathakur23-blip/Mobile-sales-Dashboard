import os
import re

app_path = "app.py"

admin_routes = """
@app.route('/prepare_paper')
def prepare_paper():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('prepare_paper.html', username=session.get('username'))

@app.route('/upload_material')
def upload_material():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('upload_material.html', username=session.get('username'))

@app.route('/check_answers')
def check_answers():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('check_answers.html', username=session.get('username'))
"""

student_routes = """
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
    return render_template('exam_result.html', username=session.get('username'))

@app.route('/upcoming_exams')
def upcoming_exams():
    if session.get('userType') != 'student': return redirect(url_for('login'))
    return render_template('upcoming_exams.html', username=session.get('username'))
"""

with open(app_path, 'r') as f:
    app_code = f.read()

if '/prepare_paper' not in app_code:
    app_code = app_code.replace("@app.route('/logout')", admin_routes + student_routes + "\n@app.route('/logout')")
    with open(app_path, 'w') as f:
        f.write(app_code)


ADMIN_PAGES = [
    ('prepare_paper', 'Prepare Question Paper', 'Create and manage question papers for upcoming examinations.'),
    ('upload_material', 'Upload Prep Material', 'Upload study notes, previous year question papers.'),
    ('check_answers', 'Check & Score Answers', 'Review student submissions, evaluate subjective answers.')
]

STUDENT_PAGES = [
    ('question_paper', 'Active Question Paper', 'Access your active question papers.'),
    ('preparation', 'Preparation Materials', 'Access sample papers, short notes, practice problems.'),
    ('exam_result', 'Exam Results', 'View your subject-wise scores.'),
    ('upcoming_exams', 'Upcoming & Timetable', 'Check schedule for upcoming exams.')
]

def update_links(role):
    html_file = f"templates/{role}_dashboard.html"
    with open(html_file, 'r') as f:
        content = f.read()

    if role == 'admin':
        content = content.replace('href="#" class="active"><i class="fas fa-home">', 'href="{{ url_for(\'admin_dashboard\') }}" class="active"><i class="fas fa-home">')
        content = content.replace('href="#"><i class="fas fa-file-alt">', 'href="{{ url_for(\'prepare_paper\') }}"><i class="fas fa-file-alt">')
        content = content.replace('href="#"><i class="fas fa-upload">', 'href="{{ url_for(\'upload_material\') }}"><i class="fas fa-upload">')
        content = content.replace('href="#"><i class="fas fa-check-square">', 'href="{{ url_for(\'check_answers\') }}"><i class="fas fa-check-square">')
        
        # update card buttons too
        content = content.replace('<a href="#" class="btn">Create Paper</a>', '<a href="{{ url_for(\'prepare_paper\') }}" class="btn">Create Paper</a>')
        content = content.replace('<a href="#" class="btn">Upload Files</a>', '<a href="{{ url_for(\'upload_material\') }}" class="btn">Upload Files</a>')
        content = content.replace('<a href="#" class="btn">Grade Students</a>', '<a href="{{ url_for(\'check_answers\') }}" class="btn">Grade Students</a>')
        
    elif role == 'student':
        content = content.replace('href="#" class="active"><i class="fas fa-home">', 'href="{{ url_for(\'student_dashboard\') }}" class="active"><i class="fas fa-home">')
        content = content.replace('href="#"><i class="fas fa-book-open">', 'href="{{ url_for(\'question_paper\') }}"><i class="fas fa-book-open">')
        content = content.replace('href="#"><i class="fas fa-layer-group">', 'href="{{ url_for(\'preparation\') }}"><i class="fas fa-layer-group">')
        content = content.replace('href="#"><i class="fas fa-chart-line">', 'href="{{ url_for(\'exam_result\') }}"><i class="fas fa-chart-line">')
        content = content.replace('href="#"><i class="fas fa-calendar-alt">', 'href="{{ url_for(\'upcoming_exams\') }}"><i class="fas fa-calendar-alt">')
        
        # update card buttons too
        content = content.replace('<a href="#" class="btn">Take Exam</a>', '<a href="{{ url_for(\'question_paper\') }}" class="btn">Take Exam</a>')
        content = content.replace('<a href="#" class="btn">Start Prep</a>', '<a href="{{ url_for(\'preparation\') }}" class="btn">Start Prep</a>')
        content = content.replace('<a href="#" class="btn">View Results</a>', '<a href="{{ url_for(\'exam_result\') }}" class="btn">View Results</a>')
        content = content.replace('<a href="#" class="btn">View Schedule</a>', '<a href="{{ url_for(\'upcoming_exams\') }}" class="btn">View Schedule</a>')

    with open(html_file, 'w') as f:
        f.write(content)

    return content

admin_base = update_links('admin')
student_base = update_links('student')

def make_html(name, title, desc, role):
    base_content = admin_base if role == 'admin' else student_base
    
    # Remove active class from Dashboard link
    base_content = base_content.replace('class="active"><i class="fas fa-home">', '><i class="fas fa-home">')
    
    # Add active class to current page
    if name == 'prepare_paper': base_content = base_content.replace('<i class="fas fa-file-alt">', 'class="active"><i class="fas fa-file-alt">')
    elif name == 'upload_material': base_content = base_content.replace('<i class="fas fa-upload">', 'class="active"><i class="fas fa-upload">')
    elif name == 'check_answers': base_content = base_content.replace('<i class="fas fa-check-square">', 'class="active"><i class="fas fa-check-square">')
    elif name == 'question_paper': base_content = base_content.replace('<i class="fas fa-book-open">', 'class="active"><i class="fas fa-book-open">')
    elif name == 'preparation': base_content = base_content.replace('<i class="fas fa-layer-group">', 'class="active"><i class="fas fa-layer-group">')
    elif name == 'exam_result': base_content = base_content.replace('<i class="fas fa-chart-line">', 'class="active"><i class="fas fa-chart-line">')
    elif name == 'upcoming_exams': base_content = base_content.replace('<i class="fas fa-calendar-alt">', 'class="active"><i class="fas fa-calendar-alt">')

    main_pattern = r'(<main class="main-content">)(.*?)(</main>)'
    
    new_main = f'''<main class="main-content">
            <div class="topbar">
                <h1>{title}</h1>
                <div class="user-info">
                    <span style="font-weight: 600;">{{{{ username }}}}</span>
                    <div class="avatar"><i class="fas fa-user-circle"></i></div>
                </div>
            </div>
            <div class="card" style="min-height: 400px;">
                <h2>{title}</h2>
                <p style="margin-top: 1rem; color: var(--text-secondary);">{desc}</p>
                <div style="margin-top: 2rem; padding: 3rem; border: 2px dashed var(--surface-border); border-radius: 1rem; text-align: center;">
                    <i class="fas fa-tools" style="font-size: 3rem; color: var(--primary); margin-bottom: 1rem;"></i>
                    <h3 style="color: var(--text-primary); margin-bottom: 0.5rem;">Coming Soon</h3>
                    <p style="color: var(--text-secondary);">This module is currently under development.</p>
                </div>
            </div>
        </main>'''
    
    new_content = re.sub(main_pattern, new_main.replace('\\', '\\\\'), base_content, flags=re.DOTALL)
    
    with open(f'templates/{name}.html', 'w') as f:
        f.write(new_content)

for p in ADMIN_PAGES: make_html(*p, 'admin')
for p in STUDENT_PAGES: make_html(*p, 'student')
