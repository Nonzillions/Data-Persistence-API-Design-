from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from datetime import datetime, timezone

app = Flask(__name__)
CORS(app)  # This handles CORS headers

@app.route('/api/classify', methods=['GET'])
def classify_name():
    # Get name parameter
    name = request.args.get('name')
    
    # Validation - Missing or empty name
    if not name or name.strip() == "":
        return jsonify({
            "status": "error",
            "message": "Missing or empty name parameter"
        }), 400
    
    # Validation - Not a string
    if not isinstance(name, str):
        return jsonify({
            "status": "error", 
            "message": "name is not a string"
        }), 422
    
    try:
        # Call Genderize API
        response = requests.get("https://api.genderize.io/", params={"name": name})
        response.raise_for_status()
        data = response.json()
        
        # Check if we got valid prediction
        if data.get("gender") is None or data.get("count", 0) == 0:
            return jsonify({
                "status": "error",
                "message": "No prediction available for the provided name"
            }), 404
        
        # Extract data
        gender = data["gender"]
        probability = data["probability"]
        sample_size = data["count"]
        
        # Calculate confidence
        is_confident = (probability >= 0.7) and (sample_size >= 100)
        
        # Generate timestamp (UTC, ISO 8601)
        processed_at = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
        
        # Return success response
        return jsonify({
            "status": "success",
            "data": {
                "name": name.lower(),
                "gender": gender,
                "probability": probability,
                "sample_size": sample_size,
                "is_confident": is_confident,
                "processed_at": processed_at
            }
        })
        
    except requests.exceptions.Timeout:
        return jsonify({
            "status": "error",
            "message": "External API timeout"
        }), 500
    except requests.exceptions.HTTPError as e:
        return jsonify({
            "status": "error",
            "message": f"External API error: {e.response.status_code}"
        }), 502
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Internal server error: {str(e)}"
        }), 500

# This is what PythonAnywhere needs
application = app