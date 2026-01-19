"""
Script to pre-export PDFs for all jobs in both Math and German.
"""

import json
import os
import zipfile
import tempfile
import shutil
from io import BytesIO
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load data
german_elements_path = os.path.join(BASE_DIR, 'data', 'germanElements.json')
math_elements_path = os.path.join(BASE_DIR, 'data', 'mathElements.json')
job_names_path = os.path.join(BASE_DIR, 'data', 'jobIdsToJobNames.json')

with open(german_elements_path, 'r') as f:
    german_elements = json.load(f)

with open(math_elements_path, 'r') as f:
    math_elements = json.load(f)

with open(job_names_path, 'r') as f:
    job_labels = json.load(f)

# Build target mappings
german_targets = {}
for element in german_elements:
    elem_id = element['data']['id']
    if "profile" in element['data']:
        for target in element['data']['profile']:
            if target not in german_targets:
                german_targets[target] = [elem_id]
            else:
                german_targets[target].append(elem_id)

math_targets = {}
for element in math_elements:
    elem_id = element['data']['id']
    if "profile" in element['data']:
        for target in element['data']['profile']:
            if target not in math_targets:
                math_targets[target] = [elem_id]
            else:
                math_targets[target].append(elem_id)


def export_job_pdfs(job_id):
    """
    Generate PDFs for both German and Math for a single job.
    
    Args:
        job_id: The job ID (e.g., "JBCoif030")
    
    Returns:
        dict with keys "german" and "math", each containing (pdf_bytes, filename)
    """
    job_name = job_labels.get(job_id, job_id)
    results = {}
    
    # Process German
    if job_id in german_targets:
        elements = german_targets[job_id]
        # Create a simple SVG representation
        svg_content = create_job_svg(elements, job_name, "Deutsch")
        pdf_bytes = svg_to_pdf(svg_content)
        pdf_filename = f"Kompetenzen-Deutsch-{job_name}.pdf"
        results["german"] = (pdf_bytes, pdf_filename)
    
    # Process Math
    if job_id in math_targets:
        elements = math_targets[job_id]
        svg_content = create_job_svg(elements, job_name, "Mathematik")
        pdf_bytes = svg_to_pdf(svg_content)
        pdf_filename = f"Kompetenzen-Mathematik-{job_name}.pdf"
        results["math"] = (pdf_bytes, pdf_filename)
    
    return results


def create_job_svg(elements, job_name, subject):
    """Create a simple SVG listing the competencies for a job."""
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600">
  <defs>
    <style>
      .title {{ font-size: 24px; font-weight: bold; }}
      .subject {{ font-size: 18px; fill: #666; }}
      .competency {{ font-size: 12px; fill: #333; }}
    </style>
  </defs>
  <rect width="800" height="600" fill="white"/>
  <text x="40" y="50" class="title">{job_name}</text>
  <text x="40" y="80" class="subject">{subject}</text>
'''
    
    # Add competencies
    y_pos = 120
    for i, elem in enumerate(elements[:50]):  # Limit to 50 per page
        svg += f'  <text x="40" y="{y_pos}" class="competency">• {elem}</text>\n'
        y_pos += 20
        if y_pos > 550:
            break
    
    svg += '</svg>'
    return svg


def svg_to_pdf(svg_content):
    """Convert SVG content to PDF bytes."""
    try:
        svg_bytes = BytesIO(svg_content.encode('utf-8'))
        drawing = svg2rlg(svg_bytes)
        
        if drawing:
            pdf_buffer = BytesIO()
            renderPDF.drawToFile(drawing, pdf_buffer, fmt='PDF')
            pdf_buffer.seek(0)
            return pdf_buffer.getvalue()
    except Exception as e:
        print(f"Error converting SVG to PDF: {e}")
    
    return None


def sanitize_filename(filename):
    """Remove invalid characters from filename."""
    invalid_chars = ['/', '\\', ':', '*', '?', '"', '<', '>', '|']
    for char in invalid_chars:
        filename = filename.replace(char, '_')
    return filename


def create_package_zip(job_id, debug=False):
    """
    Create a ZIP package with PDFs for a job in both languages.
    If debug=True, saves PDFs directly without ZIP compression.
    Saves to 'export_packages/' folder.
    """
    job_name = job_labels.get(job_id, job_id)
    safe_job_name = sanitize_filename(job_name)
    pdfs = export_job_pdfs(job_id)
    
    if not pdfs:
        print(f"No PDFs generated for {job_id}")
        return None
    
    # Create export directory if it doesn't exist
    export_dir = os.path.join(BASE_DIR, 'export_packages')
    os.makedirs(export_dir, exist_ok=True)
    
    if debug:
        # Debug mode: Save PDFs directly without ZIP
        for subject, (pdf_bytes, filename) in pdfs.items():
            if pdf_bytes:
                safe_filename = sanitize_filename(filename)
                pdf_path = os.path.join(export_dir, safe_filename)
                with open(pdf_path, 'wb') as f:
                    f.write(pdf_bytes)
                print(f"✓ Created: {pdf_path}")
    else:
        # Create ZIP file
        zip_filename = os.path.join(export_dir, f"{safe_job_name}_Kompetenzen.zip")
        
        with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for subject, (pdf_bytes, filename) in pdfs.items():
                if pdf_bytes:
                    zipf.writestr(filename, pdf_bytes)
        
        print(f"✓ Created: {zip_filename}")


def export_all_jobs(debug=False):
    """Export PDFs for all jobs."""
    print("Starting export of all job PDFs...")
    print(f"Found {len(job_labels)} jobs\n")
    
    for job_id in job_labels.keys():
        create_package_zip(job_id, debug=debug)
    
    print("\n✓ All exports complete!")


if __name__ == "__main__":
    # Example: Export for one job
    example_job = list(job_labels.keys())[0]  # First job
    print(f"Exporting PDFs for: {job_labels[example_job]}")
    create_package_zip(example_job, debug=True)  # debug=True für direkte PDFs
    
    # To export all jobs, uncomment:
    # export_all_jobs(debug=True)
