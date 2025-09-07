import os
from fpdf import FPDF

# Document Content
title = "InnovateCorp HR Policy: Remote Work"
policy_text = """
Effective Date: January 1, 2024

1. Introduction
InnovateCorp is committed to offering flexible work arrangements. This policy outlines the guidelines and expectations for remote work. The flagship project for Q3 2025 is codenamed 'Project Aurora'.

2. Eligibility
All full-time employees with a tenure of at least six months are eligible to apply for remote work. Approval is subject to manager discretion and role suitability. The performance review cycle is biannual.

3. Equipment
InnovateCorp will provide essential equipment, including a laptop and monitor. Employees are responsible for maintaining a secure and reliable internet connection. The designated support channel for IT issues is the HelpDesk portal.

4. Communication
Remote employees are expected to be available online via Slack and email during their agreed-upon working hours. Regular team check-ins are mandatory. All confidential information must be handled in accordance with the company's data security protocol.
"""

# PDF Creation
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", 'B', 16)
pdf.cell(0, 10, title, 0, 1, 'C')
pdf.ln(10) # Add a little space
pdf.set_font("Arial", '', 12)
pdf.multi_cell(0, 10, policy_text)

# --- THIS IS THE CORRECTED PART ---
# Get the directory of the current script
script_dir = os.path.dirname(__file__) 
# Go up one level to the project root, then into the 'data' folder
output_path = os.path.join(script_dir, "..", "data", "hr_policy.pdf")
# Make sure the path is absolute
output_path = os.path.abspath(output_path)
# --- END OF CORRECTION ---

pdf.output(output_path)

print(f"Successfully created sample PDF at: {output_path}")