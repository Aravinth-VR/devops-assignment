from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/infer', methods=['POST'])
def infer():

    data = request.json

    text = data.get("text", "")

    result = text.upper()

    return jsonify({
        "input": text,
        "result": result
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)