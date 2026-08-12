 Cosmic Knowledge Q&A Assistant
A lightweight web application for exploring the universe, built with Flask + Ollama. Ask anything about planets, stars, black holes, galaxies, or cosmology – the AI responds with clear, accessible explanations.

Features
AI-powered Q&A – Uses gemma2:2b (Ollama) to answer space‑related questions.

Built‑in knowledge base – Includes quick facts across five categories: planets, stars, galaxies, black holes, and cosmology.

Clean interactive UI – Minimalist frontend with instant question‑and‑answer flow.

CORS enabled – Easy to separate frontend and backend if needed.

Tech Stack
Backend: Flask (Python)

Frontend: HTML + CSS + JavaScript (static files)

AI Model: Ollama + Gemma2:2b (easily switch to other models)

Dependencies: pip + requirements.txt

Installation & Setup
1. Clone the repository
bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
2. Create and activate a virtual environment (recommended)
bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
# or venv\Scripts\activate  # Windows
3. Install Python dependencies
bash
pip install -r requirements.txt
Make sure requirements.txt contains:

text
Flask
flask-cors
ollama
4. Install and run Ollama
This project relies on Ollama to serve the large language model.

Install Ollama from the official website for your OS.

Pull the default model (or another of your choice):

bash
ollama pull gemma2:2b
To use a different model, change the LLM_MODEL variable in app.py, and ensure you have pulled that model with ollama pull <model>.

5. Add the frontend files
Create a folder named frontend in the project root and place your index.html (and any CSS/JS assets) inside it. The root route / will serve this file automatically.

Running the Application
In the project root, run:

bash
python app.py
You’ll see Running on http://127.0.0.1:3000. Open that URL in your browser to start chatting about the cosmos.

📁 Project Structure
text
.
├── app.py                 # Main application
├── frontend/              # Static frontend files
│   └── index.html
├── requirements.txt       # Python dependencies
└── README.md              # This file
 API Endpoints
Method	Endpoint	Description
GET	/	Serves the frontend page
GET	/api/cosmic-knowledge	Returns the built‑in knowledge base as JSON (categories + content)
POST	/api/ask-universe	Sends a question and returns the AI answer (expects JSON with user_input)
Example request
bash
curl -X POST http://localhost:3000/api/ask-universe \
  -H "Content-Type: application/json" \
  -d '{"user_input": "What is a black hole?"}'
Example response:

json
{
  "success": true,
  "answer": "A black hole is a region of spacetime where gravity is so strong that nothing, not even light, can escape from its event horizon..."
}
License
This project is released under the MIT License – feel free to use, modify, and distribute it.

Contributing
Issues and pull requests are welcome! If you have improvements or find bugs, please open an issue or submit a PR.

Happy space exploration! 
