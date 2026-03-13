# IEEE SLD Auto — AI Tool for Single Line Diagram Automation

This project automates the creation of **Single Line Diagrams (SLDs)** using **Artificial Intelligence**.  
It integrates **YOLOv8 for symbol detection** and **Gemini (text-to-JSON)** for understanding human-language electrical system descriptions.  
The output is an accurate, editable and digitalized IEEE-compliant SLD diagram.

---

## Features
- **AI-Based Detection:** Detects electrical components (transformer, generator, breaker, etc.) using YOLOv8.
- **Text-to-Diagram:** Converts human input into SLD structure using Gemini.
- **Automatic JSON Conversion:** Combines image or text inputs into a unified JSON format.
- **SLD Generation:** Auto-draws IEEE SLDs from JSON.
- **Validation:** (Optional) GNN-based validation of connections.
- **Web Interface:** Streamlit/Gradio frontend for real-time visualization.

---

## Project Structure
ieee_sld_auto/
│
├── README.md # Overview, setup, usage
├── requirements.txt # Dependencies
├── .gitignore # Ignore unwanted files
│
├── datasets/
│ ├── yolov8/ # YOLOv8 dataset (images + labels)
│ └── symbols/ # IEEE symbol images
│
├── yolov8_training/ # Training and weights
├── yolov8_to_json/ # Convert YOLO outputs to JSON
├── gemini_to_json/ # Convert text to JSON
├── sld_integration/ # Generate SLD from JSON
├── frontend/ # Web UI
├── notebooks/ # Jupyter/Colab experiments
└── outputs/ # Final generated diagrams


---

##  Setup

### Clone the Repository
```bash
git clone https://github.com/Lokeshkwaran/ieee_sld_auto.git
cd ieee_sld_auto

### Create Virtual Environment 
python -m venv venv
venv\Scripts\activate    # On Windows
# or
source venv/bin/activate # On Mac/Linux

### Install Dependencies
pip install -r requirements.txt

### Run Demo Notebook (Colab or Jupyter)
jupyter notebook notebooks/demo_pipeline.ipynb

Example Workflow

Here’s how the AI-based SLD Automation pipeline works

from yolov8_to_json.predict import run_yolo_detection
from sld_integration.generate_sld import generate_sld

# Step 1: Detect IEEE symbols from an SLD image
detections_json = run_yolo_detection("datasets/test_sld.png", model_path="yolov8_training/trained_model/best.pt")

# Step 2: Generate the SLD diagram from detected symbols
generate_sld(detections_json, output_path="outputs/diagrams/generated_sld.png")

print("SLD Diagram generated successfully!")

Output Example

After running the pipeline, you’ll get:

outputs/
 ├── diagrams/
 │   ├── generated_sld.png        # From YOLO detection
 │   ├── text_based_sld.png       # From Gemini text input
 │   └── final_sld.png            # Combined + validated SLD

Future Enhancements

Integrate real-time power flow analysis

Auto-layout optimization using graph theory

Export SLDs to CAD or Canva format

Web dashboard with Firebase backend

## License

MIT License © 2025 Lokesh Kwaran
---

Once you paste this and save your file:
1. Run these commands to update it on GitHub:
   ```powershell
   git add README.md
   git commit -m "Updated full project README"
   git push


