from flask import Flask, request, jsonify, render_template
from gemini_client import send_prompt_to_gemini, send_prompt_json

app = Flask(__name__)

# Web UI
@app.route("/")
def home():
    return render_template("index.html")

"""
 #data.get() is a dictionary method used to safely access a key’s value without throwing an error
 ("prompt","") - return prompt else empty string
"""
@app.route("/ask", methods=["POST"])

def ask_gemini():
    data= request.json # get json data sent by user
    prompt = data.get("prompt","")
    result = send_prompt_to_gemini(prompt) #return dic
    return jsonify(result) # conv py{list,dic} to json

# API endpoint for JSON structured response
@app.route("/ask-json", methods=["POST"])
def ask_gemini_json():
    data = request.json
    prompt = data.get("prompt", "")

    result = send_prompt_json(prompt)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)
