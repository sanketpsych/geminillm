# Resume Information Extraction System
### Week 2 – LLM Integration and Structured Output

## 1. Project Title

**Resume Information Extraction System Using Google Gemini**

## 2. Project Objective

The objective of this project is to automate the extraction of candidate information from unstructured resume documents using Google's Gemini API.

The system accepts PDF resumes or plain-text input, processes the content using a Large Language Model (LLM), and converts the extracted information into structured JSON format.

### Key Objectives

- Extract candidate details such as name, phone number, email, skills, education, and work experience.
- Integrate Google Gemini API through a reusable LLM client.
- Generate consistent structured JSON responses.
- Handle complete, incomplete, ambiguous, invalid, and non-resume inputs.
- Implement error handling for API failures, request timeouts, and invalid responses.
- Use mocking and Pytest to test application behaviour without making real API calls.

## 3. Testing and Running Setup

### Prerequisites

- Python 3.12
- Google Gemini API key
- pip package manager
- Git

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd Gemini
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
```

The `.env.example` file provides a template for the required environment variables.

**Important:** Never commit your actual `.env` file or API key to GitHub.

### Step 5: Run the Application

```bash
python -m src.main.py
```

### Step 6: Run Automated Tests

Execute the complete test suite:

```bash
python -m pytest -v
```

Run a specific test file:

```bash
python -m pytest tests/test_client.py -v
```

### Testing Approach

The project uses Pytest and mocked Gemini responses to test different scenarios without making actual API requests.

Test scenarios include:

- Successful resume extraction.
- Non-resume document handling.
- Incomplete and ambiguous inputs.
- Invalid and truncated JSON responses.
- Invalid email and phone numbers.
- Invalid enum values and unexpected fields.
- Gemini API failures.
- Request timeout handling.

## 4. Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Google Gemini API | LLM-based resume information extraction |
| Pydantic | Structured JSON schema and data validation |
| Jinja2 | Reusable prompt template management |
| PyPDF | Extracting text from PDF resumes |
| Python-dotenv | Environment variable management |
| Pytest | Automated testing |
| Pytest-mock | Mocking external API dependencies |

## 5. Design Approach

The project follows a modular architecture in which each component has a separate responsibility.

### Processing Workflow

```text
       Resume Input
       (PDF / Text)
             |
             v
      Text Extraction
             |
             v
      Jinja2 Prompt
         Template
             |
             v
       Gemini Client
             |
             v
       Gemini API
             |
             v
       JSON Response
             |
             v
    Pydantic Validation
             |
       +-----+-----+
       |           |
     Valid       Invalid
       |           |
       v           v
   Business    Error Handling
     Logic
       |
       v
  Structured JSON
       |
       v
    Final Output
```

### Key Design Decisions

1. **Modular Architecture:** Separates API communication, prompt management, text extraction, validation, and business logic.
2. **Reusable LLM Client:** Keeps Gemini API communication independent of the main extraction workflow.
3. **Jinja2 Prompt Templates:** Stores prompts separately from Python code for easier maintenance and modification.
4. **Pydantic Validation:** Ensures generated JSON follows the expected structure and data types.
5. **Custom Error Handling:** Handles API failures, timeouts, JSON parsing errors, and validation failures.
6. **Mock Testing:** Uses predefined Gemini responses to test different application scenarios without consuming API quota.

## 6. Project Structure

```text
Gemini/
│
├── src/
│   └── resume_extractor/
│       ├── __init__.py
│       ├── client.py
│       ├── config.py
│       ├── exceptions.py
│       ├── extractor.py
│       ├── prompt.py
│       ├── resume_schema.py
│       └── text_extractor.py
│
├── prompts/
│   └── resume_prompt.jinja2
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── mock_responses.py
│   ├── test_client.py
│   ├── test_extractor.py
│   └── test_validator.py
│
├── .env
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| client.py | Handles communication with Gemini API |
| config.py | Manages application configuration |
| exceptions.py | Defines custom exceptions |
| extractor.py | Coordinates the resume extraction workflow |
| prompt.py | Manages prompt preparation |
| resume_schema.py | Defines the Pydantic response schema |
| text_extractor.py | Extracts text from PDF documents |
| resume_prompt.jinja2 | Stores the reusable prompt template |
| mock_responses.py | Stores predefined fake Gemini responses |
| conftest.py | Provides reusable Pytest fixtures |
| test_client.py | Tests LLM client behaviour |
| test_extractor.py | Tests resume extraction functionality |
| test_validator.py | Tests response validation |


## 7. Limitations

- Extraction accuracy depends on the quality and readability of the input resume.
- Scanned PDF documents may require OCR support.
- Complex layouts, tables, and multiple-column resumes may affect text extraction.
- Gemini API availability and rate limits can affect application execution.
- LLM-generated responses may vary between requests.
- Missing information cannot be recovered if it is not available in the original resume.
- Processing multiple resumes requires additional API requests and quota management.

## 8. Future Scope

- Implement batch processing for multiple resume PDFs.
- Export extracted candidate information into CSV and Excel files.
- Add OCR support for scanned resumes.
- Improve extraction accuracy through prompt optimization.
- Implement retry mechanisms with exponential backoff for temporary API failures.
- Add field-level extraction accuracy checks using labelled test data.
- Introduce a database to store extracted candidate information.
- Develop a web-based interface for uploading resumes and viewing extracted results.
- Support additional document formats.

---

