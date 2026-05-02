import os

app_path = "app.py"

with open(app_path, "r") as f:
    app_text = f.read()

orig_route = """@app.route('/manage_students')
def manage_students():
    if session.get('userType') != 'admin': return redirect(url_for('login'))
    return render_template('manage_students.html', username=session.get('username'))"""

new_routes = """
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
"""

if "students_db =" not in app_text:
    app_text = app_text.replace(orig_route, new_routes)
    with open(app_path, "w") as f:
        f.write(app_text)

# HTML file update
html_path = "templates/manage_students.html"
with open(html_path, "r") as f:
    html = f.read()

start_idx = html.find('<div style="display: flex; gap: 1rem; margin-bottom: 1.5rem;">')
end_idx = html.find('</div>\n        </div>\n    </main>')

new_html_content = """<div style="display: flex; gap: 1rem; margin-bottom: 1.5rem;">
                <input type="text" placeholder="Search students by name or ID..." style="flex-grow: 1; padding: 0.85rem 1rem; background: var(--input-bg); border: 1px solid var(--surface-border); border-radius: 0.5rem; color: var(--text-primary);">
                <button onclick="addStudent()" class="btn" style="width: auto;"><i class="fas fa-plus"></i> Add Student</button>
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
                        {% for st in students %}
                        <tr style="border-bottom: 1px solid var(--surface-border);">
                            <td style="padding: 1rem;">#{{ st.id }}</td>
                            <td style="padding: 1rem;">{{ st.name }}</td>
                            <td style="padding: 1rem;">{{ st.email }}</td>
                            <td style="padding: 1rem; color: {% if st.status == 'Active' %}#10b981{% else %}#f59e0b{% endif %}; font-weight: 600;">{{ st.status }}</td>
                            <td style="padding: 1rem;">
                                <a href="javascript:void(0)" onclick="editStudent('{{ st.id }}', '{{ st.name }}', '{{ st.status }}')" style="color: #3b82f6; margin-right: 1rem;"><i class="fas fa-edit"></i></a>
                                <a href="javascript:void(0)" onclick="deleteStudent('{{ st.id }}')" style="color: #ef4444;"><i class="fas fa-trash"></i></a>
                            </td>
                        </tr>
                        {% endfor %}
                    </tbody>
                </table>
            </div>

            <script>
            function addStudent() {
                let name = prompt("Enter student's full name:");
                if(!name) return;
                let email = prompt("Enter student's email/username:");
                if(!email) return;
                let s_id = "ST-" + Math.floor(1000 + Math.random() * 9000);
                
                fetch('/api/add_student', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({id: s_id, name: name, email: email, status: "Active"})
                }).then(() => window.location.reload());
            }

            function editStudent(id, oldName, oldStatus) {
                let newName = prompt("Edit student's name:", oldName);
                if(newName === null) return;
                let newStatus = prompt("Edit status (Active/Suspended):", oldStatus);
                if(newStatus === null) return;
                
                fetch('/api/edit_student', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({id: id, name: newName, status: newStatus})
                }).then(() => window.location.reload());
            }

            function deleteStudent(id) {
                if(confirm("Are you sure you want to permanently delete student #" + id + "?")) {
                    fetch('/api/delete_student', {
                        method: 'POST',
                        headers: {'Content-Type': 'application/json'},
                        body: JSON.stringify({id: id})
                    }).then(() => window.location.reload());
                }
            }
            </script>
"""

if start_idx != -1 and end_idx != -1:
    s_full = html[:start_idx] + new_html_content + html[end_idx:]
    with open(html_path, "w") as f:
        f.write(s_full)
