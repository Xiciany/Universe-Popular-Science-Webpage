from flask import Flask, request, jsonify
import os
from flask_cors import CORS
import ollama

app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

# LLM configuration
LLM_MODEL = 'gemma2:2b'

# Universe Q&A prompt template
UNIVERSE_PROMPT_TEMPLATE = """
You are a professional cosmic science educator with deep knowledge of astronomy and cosmology.

User's question: {user_input}

Please provide a professional yet easy-to-understand answer, keep it concise:
"""

# Cosmic knowledge base
COSMIC_KNOWLEDGE = {
    "Planets": [
        "The solar system has eight planets, in order from the Sun: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune.",
        "Jupiter is the largest planet in the solar system, over 1,300 times the volume of Earth, composed mainly of hydrogen and helium.",
        "Mars is called the Red Planet because its surface is rich in iron oxide, giving it a reddish appearance.",
        "Venus is the hottest planet in the solar system, with surface temperatures reaching 462°C, even at night."
    ],
    "Stars": [
        "Stars are luminous spheres of plasma held together by gravity. The Sun is the closest star to Earth.",
        "A star's lifetime depends on its mass. More massive stars live shorter lives, ranging from millions to billions of years.",
        "When a massive star exhausts its nuclear fuel, it explodes as a supernova, possibly leaving behind a neutron star or black hole.",
        "The Big Dipper is part of the constellation Ursa Major. These stars are not physically related; they only appear close from Earth."
    ],
    "Galaxies": [
        "The Milky Way is the galaxy containing our solar system, about 100,000 light-years across and home to 100–400 billion stars.",
        "Galaxies come in various types, including elliptical, spiral, and irregular galaxies.",
        "The Andromeda Galaxy is the nearest large galaxy to the Milky Way and is expected to collide and merge with us in about 4 billion years.",
        "A galaxy cluster is a massive structure bound by gravity, containing hundreds to thousands of galaxies."
    ],
    "Black Holes": [
        "A black hole is a region of spacetime where gravity is so strong that nothing, not even light, can escape its event horizon, formed from the collapse of massive stars.",
        "Black holes have extremely strong gravity that warps spacetime, but at a distance, their gravity is the same as a star of equivalent mass.",
        "Black holes cannot be observed directly, but they are detected through their gravitational effects on surrounding matter and the radiation from accretion disks.",
        "At the center of the Milky Way lies a supermassive black hole called Sagittarius A*, with a mass about 4 million times that of the Sun."
    ],
    "Cosmology": [
        "The Big Bang theory is the most widely accepted explanation for the origin of the universe, proposing that it began from a singularity about 13.8 billion years ago.",
        "The universe is expanding at an accelerating rate, which led to the concept of dark energy.",
        "The observable universe is about 93 billion light-years in diameter, while the entire universe may be much larger.",
        "Ordinary matter makes up only about 5% of the universe; dark matter accounts for ~27%, and dark energy ~68%. The true nature of the latter two remains a mystery."
    ]
}


@app.route('/')
def index():
    """Serve the frontend page."""
    return app.send_static_file('index.html')


@app.route('/api/cosmic-knowledge', methods=['GET'])
def get_cosmic_knowledge():
    """Retrieve the cosmic knowledge categories and content."""
    return jsonify({
        'categories': list(COSMIC_KNOWLEDGE.keys()),
        'knowledge': COSMIC_KNOWLEDGE
    })


@app.route('/api/ask-universe', methods=['POST'])
def ask_universe():
    """Process a cosmic Q&A request (no conversation history)."""
    try:
        data = request.json
        user_input = data.get('user_input', '').strip()

        if not user_input:
            return jsonify({'error': 'Please enter a question'}), 400

        # Build the prompt
        prompt = UNIVERSE_PROMPT_TEMPLATE.format(
            user_input=user_input
        )

        # Generate answer with LLM
        response = ""
        for chunk in ollama.generate(model=LLM_MODEL, prompt=prompt, stream=True):
            if not chunk['done']:
                response += chunk['response']

        return jsonify({
            'success': True,
            'answer': response.strip()
        })

    except Exception as e:
        return jsonify({'error': f'Failed to process the question: {str(e)}'}), 500


if __name__ == '__main__':
    # Ensure the frontend directory exists
    if not os.path.exists('frontend'):
        os.makedirs('frontend')
    print("🌌 Cosmic Q&A Assistant is running at http://127.0.0.1:3000")
    app.run(debug=True, port=3000)