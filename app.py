# app.py

import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
import spacy
from openai import OpenAI

print("[INFO] Starting Flask app...")

# Load environment variables
print("[INFO] Loading environment variables from .env...")
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("[ERROR] OPENAI_API_KEY not found in environment variables")
print("[INFO] OPENAI_API_KEY loaded successfully")

# Initialize OpenAI client
print("[INFO] Initializing OpenAI client...")
client = OpenAI(api_key=OPENAI_API_KEY)
print("[INFO] OpenAI client initialized")

# Initialize spaCy
print("[INFO] Loading spaCy model 'en_core_web_sm'...")
try:
    nlp = spacy.load("en_core_web_sm")
    print("[INFO] spaCy model loaded successfully")
except Exception as e:
    print(f"[ERROR] Failed to load spaCy model: {e}")

# Initialize Flask
app = Flask(__name__)
app.config['TEMPLATES_AUTO_RELOAD'] = True
print("[INFO] Flask app initialized")

# Home route
@app.route("/")
def index():
    print("[INFO] Serving home page")
    styles = ["photorealistic", "cartoon", "comic", "sketch"]
    return render_template("index.html", styles=styles)

# Route to generate storyboard
@app.route("/generate", methods=["POST"])
def generate_storyboard():
    print("[INFO] /generate route called")
    try:
        data = request.get_json()
        print(f"[DEBUG] Received request data: {data}")

        narrative = data.get("narrative", "")
        character_desc = data.get("character", "")
        style = data.get("style", "photorealistic")
        refine = data.get("refine", True)

        if not narrative:
            print("[WARN] Narrative is missing in request")
            return jsonify({"error": "Narrative is required"}), 400

        print("[INFO] Refinement flag:", refine)

        # Refine narrative using ChatCompletion if refine is True
        if refine:
            print("[INFO] Refining narrative using GPT-4o-mini...")
            try:
                llm_response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful assistant that generates storyboard panels from a narrative."
                        },
                        {
                            "role": "user",
                            "content": f"Refine this narrative and split it into 6-8 storyboard panels:\n\n{narrative}\n\nCharacter description: {character_desc}"
                        }
                    ]
                )
                refined_narrative = llm_response.choices[0].message.content
                print("[INFO] Narrative refined successfully")
                print(f"[DEBUG] Refined narrative:\n{refined_narrative}")
            except Exception as e:
                print(f"[ERROR] Failed to refine narrative: {e}")
                refined_narrative = narrative
                print("[INFO] Using original narrative instead")
        else:
            refined_narrative = narrative
            print("[INFO] Skipping refinement, using original narrative")

        # Split refined narrative into panels
        panels_text = refined_narrative.split("\n\n**Panel")
        panels = []

        print(f"[INFO] Generating images for {len(panels_text)} panels...")
        for idx, panel in enumerate(panels_text):
            if panel.strip() == "":
                print(f"[WARN] Skipping empty panel at index {idx}")
                continue

            prompt = f"{panel}\n\nVisual style: {style}, consistent character: {character_desc}"
            print(f"[DEBUG] Panel {idx} prompt: {prompt}")

            try:
                # Generate image using DALL·E
                img_response = client.images.generate(
                    model="dall-e-3",
                    prompt=prompt,
                    size="1024x1024"
                )
                image_url = img_response.data[0].url
                print(f"[INFO] Image generated for panel {idx}: {image_url}")
            except Exception as e:
                print(f"[ERROR] Image generation failed for panel {idx}: {e}")
                image_url = None

            panels.append({
                "text": panel.strip(),
                "image": image_url
            })

        print("[INFO] Storyboard generation completed")
        return jsonify({
            "refined_narrative": refined_narrative,
            "panels": panels
        })

    except Exception as e:
        print(f"[ERROR] Error generating storyboard: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    print("[INFO] Running Flask app on http://localhost:port_address")
    app.run(debug=True)
