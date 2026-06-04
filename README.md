AI Engineer Take-Home Assignment – Dscribe

Overview

This project is an agentic AI system designed to transform unstructured clinical source notes into a structured discharge summary.

The system focuses on:

- Information extraction from clinical notes
- Structured discharge summary generation
- Safety and consistency checks
- Clear and maintainable workflow design

Project Structure

├── data/
│   └── sample patient files

├── src/
│   ├── extract.py
│   ├── summarize.py
│   └── validate.py

├── outputs/
│   └── generated discharge summaries

├── demo/
│   └── demo video

├── requirements.txt

└── README.md

Features

- Clinical note processing
- Automated discharge summary generation
- Structured output formatting
- Validation and error handling
- Modular agent-based workflow

Setup

1. Clone the repository

git clone <repository-url>
cd project-folder

2. Install dependencies

pip install -r requirements.txt

3. Run the application

python main.py

Approach

The solution follows a pipeline-based architecture:

1. Input clinical notes
2. Extract key medical information
3. Generate structured discharge summary
4. Validate output
5. Export final summary

Assumptions

- Input documents are synthetic patient records.
- No real patient data is used.
- Generated summaries are for assignment purposes only.

Demo

A demonstration video and supporting files are available in the Google Drive submission folder.

Author

Pratik Pawar
