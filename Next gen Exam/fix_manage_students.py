import os
import re

app_path = "app.py"

route = """
@app.route('/manage_students')
def manage_students():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('manage_students.html', username=session.get('username'))
"""

with open(app_path, 'r') as f:
    app_code = f.read()

if '/manage_students' not in app_code:
    app_code = app_code.replace("@app.route('/logout')", route + "\n@app.route('/logout')")
    with open(app_path, 'w') as f:
        f.write(app_code)

files = [
    'admin_dashboard.html',
    'prepare_paper.html',
    'upload_material.html',
    'check_answers.html'
]

for filename in files:
    path = f"templates/{filename}"
    if not os.path.exists(path): continue
    with open(path, 'r') as f:
        content = f.read()
    
    content = content.replace('href="#"><i class="fas fa-users">', 'href="{{ url_for(\'manage_students\') }}"><i class="fas fa-users">')
    
    with open(path, 'w') as f:
        f.write(content)

with open('templates/admin_dashboard.html', 'r') as f:
    content = f.read()
    
content = content.replace('class="active"><i class="fas fa-home">', '><i class="fas fa-home">')
content = content.replace('<i class="fas fa-users">', 'class="active"><i class="fas fa-users">')

main_pattern = r'(<main class="main-content">)(.*?)(</main>)'
title = "Manage Students"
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
            <p style="margin-top: 1rem; margin-bottom: 2rem; color: var(--text-secondary);">Add, remove, and manage student accounts and access.</p>
            
            <div style="display: flex; gap: 1rem; margin-bottom: 1.5rem;">
                <input type="text" placeholder="Search students by name or ID..." style="flex-grow: 1; padding: 0.85rem 1rem; background: var(--input-bg); border: 1px solid var(--surface-border); border-radius: 0.5rem; color: var(--text-primary);">
                <button class="btn" style="width: auto;"><i class="fas fa-plus"></i> Add Student</button>
            </div>
            
            <div style="overflow-x: auto;">
                <table style="width: 100%; border-collapse: collapse; text-align: left;">
                    <thead>
                        <tr style="border-bottom: 1px solid var(--surface-border);">
                            <th style="padding: 1rem;">ID</th>
                            <th style="padding: 1rem;">Student Name</th>
                            <th style="padding: 1rem;">Email Username</th>
                            <th style="padding: 1rem;">Status</th>
                            <th style="padding: 1rem;">Actions</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr style="border-bottom: 1px solid var(--surface-border);">
                            <td style="padding: 1rem;">#ST-1025</td>
                            <td style="padding: 1rem;">Anjali Sharma</td>
                            <td style="padding: 1rem;">anjali.s_@stud</td>
                            <td style="padding: 1rem; color: #10b981; font-weight: 600;">Active</td>
                            <td style="padding: 1rem;">
                                <a href="#" style="color: #3b82f6; margin-right: 1rem;"><i class="fas fa-edit"></i></a>
                                <a href="#" style="color: #ef4444;"><i class="fas fa-trash"></i></a>
                            </td>
                        </tr>
                        <tr style="border-bottom: 1px solid var(--surface-border);">
                            <td style="padding: 1rem;">#ST-1026</td>
                            <td style="padding: 1rem;">Rahul Verma</td>
                            <td style="padding: 1rem;">rahul.v_@stud</td>
                            <td style="padding: 1rem; color: #f59e0b; font-weight: 600;">Suspended</td>
                            <td style="padding: 1rem;">
                                <a href="#" style="color: #3b82f6; margin-right: 1rem;"><i class="fas fa-edit"></i></a>
                                <a href="#" style="color: #ef4444;"><i class="fas fa-trash"></i></a>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </main>'''
    
new_content = re.sub(main_pattern, new_main.replace('\\', '\\\\'), content, flags=re.DOTALL)
with open('templates/manage_students.html', 'w') as f:
    f.write(new_content)
