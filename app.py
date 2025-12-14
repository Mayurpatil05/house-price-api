import joblib
from flask import Flask,request,jsonify

try:
    MODEL_PATH='model.pkl'
    model=joblib.load(MODEL_PATH)
    print(f"Successfully loaded model from {MODEL_PATH}")
except FileNotFoundError:
    print("Error: model.pkl not found. Run train_model.py first.")
    exit()

app=Flask(__name__)

@app.route('/predict_price',methods=['POST'])
def predict():
    try:
        data=request.get_json(force=True)
    except Exception as e:
        return jsonify({"error":"Invalid JSON format."}),400
    
    try:
        sqft=data['sqft']
        beds=data['beds']
    except KeyError:
        return jsonify({"error":"Missing required fields: 'sqft' and 'beds'."}),400
    
    features=[[sqft,beds]]

    predicted_price_k=model.predict(features)[0]

    predicted_price_usd=round(predicted_price_k*1000,2)

    response={
        "status":"success",
        "input_sqft":sqft,
        "input_bedrooms":beds,
        "predicted_price_usd":predicted_price_usd,
        "model_used":"Multiple Linear Regression"
    }

    return jsonify(response)

if __name__=='__main__':

    print("\n--- Starting Real Estate Prediction API ---")
    print("API is available at: http://127.0.0.1:5000/predict_price")
    print("Send a POST request with JSON payload to this endpoint.")

    app.run(debug=True)