import os

def update_module(filename, new_html):
    with open(f"templates/{filename}.html", "r") as f:
        content = f.read()
    
    old_block = """<div style="margin-top: 2rem; padding: 3rem; border: 2px dashed var(--surface-border); border-radius: 1rem; text-align: center;">
                    <i class="fas fa-tools" style="font-size: 3rem; color: var(--primary); margin-bottom: 1rem;"></i>
                    <h3 style="color: var(--text-primary); margin-bottom: 0.5rem;">Coming Soon</h3>
                    <p style="color: var(--text-secondary);">This module is currently under development.</p>
                </div>"""
                
    content = content.replace(old_block, new_html)
    
    with open(f"templates/{filename}.html", "w") as f:
        f.write(content)

# ADMIN
update_module("prepare_paper", """
<div style="margin-top: 2rem;">
    <form class="form-group" style="max-width: 600px;">
        <label>Exam Title</label>
        <input type="text" placeholder="e.g. Midterm Examination" style="margin-bottom: 1rem; width: 100%;" required>
        
        <label>Subject</label>
        <input type="text" placeholder="e.g. Computer Science" style="margin-bottom: 1rem; width: 100%;" required>
        
        <label>Question Type</label>
        <select style="width: 100%; padding: 0.85rem 1rem; background: var(--input-bg); border: 1px solid var(--surface-border); border-radius: 0.5rem; color: var(--text-primary); margin-bottom: 1rem;">
            <option style="color: black" value="mcq">Multiple Choice Question (MCQ)</option>
            <option style="color: black" value="subjective">Subjective Theory</option>
        </select>
        
        <label>Question Content</label>
        <textarea rows="4" placeholder="Enter your question here..." style="width: 100%; padding: 0.85rem 1rem; background: var(--input-bg); border: 1px solid var(--surface-border); border-radius: 0.5rem; color: inherit; margin-bottom: 1rem;" required></textarea>
        
        <button type="button" class="btn" style="background: rgba(129, 140, 248, 0.1); color: var(--text-primary); border: 1px solid var(--surface-border); margin-bottom: 1rem;"><i class="fas fa-plus"></i> Add Question</button>
        <button type="submit" class="btn" style="background: #10b981; margin-top: 1rem;">Save Question Paper</button>
    </form>
</div>
""")

update_module("upload_material", """
<div style="margin-top: 2rem;">
    <form class="form-group" style="max-width: 600px;">
        <label>Material Type</label>
        <select style="width: 100%; padding: 0.85rem 1rem; background: var(--input-bg); border: 1px solid var(--surface-border); border-radius: 0.5rem; color: var(--text-primary); margin-bottom: 1rem;">
            <option style="color: black" value="sample_paper">Sample Paper</option>
            <option style="color: black" value="prev_year">Previous Year Question Paper</option>
            <option style="color: black" value="short_notes">Last Minute Short Notes</option>
            <option style="color: black" value="practice">Practice Problems</option>
        </select>
        
        <label>Subject Name</label>
        <input type="text" placeholder="e.g. Data Structures" style="margin-bottom: 1rem; width: 100%;" required>
        
        <label>Upload File (PDF/DOCX)</label>
        <input type="file" style="margin-bottom: 1.5rem; padding: 1rem; border: 2px dashed var(--surface-border); width: 100%; color: var(--text-primary);" required>
        
        <button type="submit" class="btn"><i class="fas fa-cloud-upload-alt"></i> Upload Material</button>
    </form>
</div>
""")

update_module("check_answers", """
<div style="margin-top: 2rem; overflow-x: auto;">
    <table style="width: 100%; border-collapse: collapse; text-align: left;">
        <thead>
            <tr style="border-bottom: 1px solid var(--surface-border);">
                <th style="padding: 1rem;">Student Name</th>
                <th style="padding: 1rem;">Subject</th>
                <th style="padding: 1rem;">Submitted At</th>
                <th style="padding: 1rem;">Status</th>
                <th style="padding: 1rem;">Action</th>
            </tr>
        </thead>
        <tbody>
            <tr style="border-bottom: 1px solid var(--surface-border);">
                <td style="padding: 1rem;">Anjali Sharma</td>
                <td style="padding: 1rem;">Mathematics</td>
                <td style="padding: 1rem;">2 Hours Ago</td>
                <td style="padding: 1rem; color: #f59e0b; font-weight: 600;">Pending Score</td>
                <td style="padding: 1rem;"><a href="#" class="btn" style="padding: 0.5rem 1rem; font-size: 0.85rem; width: auto;">Score</a></td>
            </tr>
            <tr style="border-bottom: 1px solid var(--surface-border);">
                <td style="padding: 1rem;">Rahul Verma</td>
                <td style="padding: 1rem;">Physics</td>
                <td style="padding: 1rem;">Yesterday</td>
                <td style="padding: 1rem; color: #10b981; font-weight: 600;">Scored (85/100)</td>
                <td style="padding: 1rem;"><a href="#" class="btn" style="padding: 0.5rem 1rem; background: var(--surface); border: 1px solid var(--surface-border); color: var(--text-primary); font-size: 0.85rem; width: auto;">Edit Score</a></td>
            </tr>
        </tbody>
    </table>
</div>
""")

# STUDENT
update_module("question_paper", """
<div style="margin-top: 2rem;">
    <div style="background: rgba(129, 140, 248, 0.1); border: 1px solid var(--primary); padding: 1.5rem; border-radius: 1rem; display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem;">
        <div>
            <h3 style="margin-bottom: 0.5rem;">Midterm Examination 2026 - Computer Science</h3>
            <p style="color: var(--text-secondary); font-size: 0.9rem;"><i class="fas fa-clock"></i> Duration: 120 Mins &nbsp; | &nbsp; <i class="fas fa-list-ol"></i> 50 Questions</p>
        </div>
        <button class="btn" style="width: auto; background: #10b981;">Start Exam</button>
    </div>
    
    <div style="padding: 1.5rem; border: 1px solid var(--surface-border); border-radius: 1rem; display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h3 style="margin-bottom: 0.5rem; color: var(--text-secondary);">Weekly Quiz - Database Systems</h3>
            <p style="color: var(--text-secondary); font-size: 0.9rem;">Closed - Missed Deadline</p>
        </div>
        <button class="btn" style="width: auto; background: var(--surface); color: var(--text-secondary); border: 1px solid var(--surface-border); cursor: not-allowed;" disabled>Closed</button>
    </div>
</div>
""")

update_module("preparation", """
<div style="margin-top: 2rem; display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 1.5rem;">
    <div style="padding: 1.5rem; border: 1px solid var(--surface-border); border-radius: 1rem; background: rgba(255,255,255,0.02);">
        <h4><i class="fas fa-file-pdf" style="color: #ef4444; margin-right: 0.5rem;"></i> Sample Papers</h4>
        <ul style="margin-top: 1rem; list-style: none; line-height: 2;">
            <li><a href="#" style="color: #818cf8; text-decoration: none;">CS 101 Sample Paper 2026</a></li>
            <li><a href="#" style="color: #818cf8; text-decoration: none;">Math 202 Sample Paper</a></li>
        </ul>
    </div>
    <div style="padding: 1.5rem; border: 1px solid var(--surface-border); border-radius: 1rem; background: rgba(255,255,255,0.02);">
        <h4><i class="fas fa-history" style="color: #f59e0b; margin-right: 0.5rem;"></i> Last Year Papers</h4>
        <ul style="margin-top: 1rem; list-style: none; line-height: 2;">
            <li><a href="#" style="color: #818cf8; text-decoration: none;">2025 Full Final Exam</a></li>
            <li><a href="#" style="color: #818cf8; text-decoration: none;">2024 Midterm Exam</a></li>
        </ul>
    </div>
    <div style="padding: 1.5rem; border: 1px solid var(--surface-border); border-radius: 1rem; background: rgba(255,255,255,0.02);">
        <h4><i class="fas fa-bolt" style="color: #10b981; margin-right: 0.5rem;"></i> Last Minute Notes</h4>
        <ul style="margin-top: 1rem; list-style: none; line-height: 2;">
            <li><a href="#" style="color: #818cf8; text-decoration: none;">DBMS Quick Revision Outline</a></li>
            <li><a href="#" style="color: #818cf8; text-decoration: none;">Data Structures Cheat Sheet</a></li>
        </ul>
    </div>
    <div style="padding: 1.5rem; border: 1px solid var(--surface-border); border-radius: 1rem; background: rgba(255,255,255,0.02);">
        <h4><i class="fas fa-laptop-code" style="color: #8b5cf6; margin-right: 0.5rem;"></i> Practice Problems</h4>
        <ul style="margin-top: 1rem; list-style: none; line-height: 2;">
            <li><a href="#" style="color: #818cf8; text-decoration: none;">Algorithms Drill Set 1</a></li>
            <li><a href="#" style="color: #818cf8; text-decoration: none;">Calculus Drill Set 2</a></li>
        </ul>
    </div>
</div>
""")

update_module("exam_result", """
<div style="margin-top: 2rem;">
    <div style="text-align: center; margin-bottom: 2rem; padding: 2rem; background: rgba(16, 185, 129, 0.1); border-radius: 1rem; border: 1px solid rgba(16, 185, 129, 0.3);">
        <h2 style="color: #10b981; font-size: 3rem; font-weight: 700;">85%</h2>
        <p style="color: var(--text-primary); font-size: 1.1rem; margin-top: 0.5rem;">Overall Total Score</p>
    </div>
    <div style="overflow-x: auto;">
        <table style="width: 100%; border-collapse: collapse; text-align: left;">
            <thead>
                <tr style="border-bottom: 1px solid var(--surface-border);">
                    <th style="padding: 1rem;">Subject</th>
                    <th style="padding: 1rem;">Exam Type</th>
                    <th style="padding: 1rem;">Marks Obtained</th>
                    <th style="padding: 1rem;">Total Marks</th>
                    <th style="padding: 1rem;">Grade</th>
                </tr>
            </thead>
            <tbody>
                <tr style="border-bottom: 1px solid var(--surface-border);">
                    <td style="padding: 1rem;">Computer Science</td>
                    <td style="padding: 1rem;">Midterm</td>
                    <td style="padding: 1rem; font-weight: bold; color: #10b981;">92</td>
                    <td style="padding: 1rem;">100</td>
                    <td style="padding: 1rem; font-weight: bold;">A+</td>
                </tr>
                <tr style="border-bottom: 1px solid var(--surface-border);">
                    <td style="padding: 1rem;">Mathematics</td>
                    <td style="padding: 1rem;">Midterm</td>
                    <td style="padding: 1rem; font-weight: bold; color: #f59e0b;">78</td>
                    <td style="padding: 1rem;">100</td>
                    <td style="padding: 1rem; font-weight: bold;">B+</td>
                </tr>
            </tbody>
        </table>
    </div>
</div>
""")

update_module("upcoming_exams", """
<div style="margin-top: 2rem;">
    <div style="display: flex; flex-direction: column; gap: 1rem;">
        <div style="padding: 1.5rem; border-left: 4px solid var(--primary); background: rgba(255,255,255,0.02); border-radius: 0 0.5rem 0.5rem 0; border-top: 1px solid var(--surface-border); border-right: 1px solid var(--surface-border); border-bottom: 1px solid var(--surface-border); display: flex; justify-content: space-between; align-items: center;">
            <div>
                <h4 style="font-size: 1.1rem; margin-bottom: 0.5rem;">Final Examination - Physics</h4>
                <p style="color: var(--text-secondary);"><i class="fas fa-map-marker-alt" style="margin-right: 0.5rem;"></i> Hall A / Online Portal</p>
            </div>
            <div style="text-align: right;">
                <p style="font-size: 1.2rem; font-weight: 700; color: #818cf8; margin-bottom: 0.25rem;">15 May 2026</p>
                <p style="color: var(--text-secondary);">10:00 AM - 01:00 PM</p>
            </div>
        </div>
        <div style="padding: 1.5rem; border-left: 4px solid #10b981; background: rgba(255,255,255,0.02); border-radius: 0 0.5rem 0.5rem 0; border-top: 1px solid var(--surface-border); border-right: 1px solid var(--surface-border); border-bottom: 1px solid var(--surface-border); display: flex; justify-content: space-between; align-items: center;">
            <div>
                <h4 style="font-size: 1.1rem; margin-bottom: 0.5rem;">Final Examination - Chemistry</h4>
                <p style="color: var(--text-secondary);"><i class="fas fa-map-marker-alt" style="margin-right: 0.5rem;"></i> Hall B / Online Portal</p>
            </div>
            <div style="text-align: right;">
                <p style="font-size: 1.2rem; font-weight: 700; color: #10b981; margin-bottom: 0.25rem;">18 May 2026</p>
                <p style="color: var(--text-secondary);">10:00 AM - 12:30 PM</p>
            </div>
        </div>
    </div>
</div>
""")
