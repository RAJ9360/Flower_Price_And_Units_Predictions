from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load models
pricePredictionModel = pickle.load(open('./pickleFiles/PricePrediction.pkl', 'rb'))
unitsPredictionModel = pickle.load(open('./pickleFiles/UnitsPrediction.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

# Price Prediction
@app.route('/pricePrediction', methods=['GET', 'POST'])
def price_prediction():
    if request.method == 'POST':
        flower = int(request.form['flowerName'])
        festival = int(request.form['festivalDayOrNot'])
        weekend = int(request.form['weekendOrNot'])
        day = int(request.form['selectTheDay'])

        features = [[flower, festival, weekend, day]]
        predicted_price = round(pricePredictionModel.predict(features)[0])

        return render_template('price_prediction_result.html',
                               flower=flower,
                               festival=festival,
                               weekend=weekend,
                               day=day,
                               predicted_price=predicted_price)

    return render_template('price_prediction.html')

# Units Prediction
@app.route('/unitsPrediction', methods=['GET', 'POST'])
def units_prediction():
    if request.method == 'POST':
        flower = int(request.form['flowerName'])
        festival = int(request.form['festivalDayOrNot'])
        day = int(request.form['selectTheDay'])
        price_category = int(request.form['selectThePriceCategory'])

        features = [[flower, festival, day, price_category]]
        predicted_units = unitsPredictionModel.predict(features)[0]

        if predicted_units == 0:
            predicted_units_category = 'Low'
        elif predicted_units == 1:
            predicted_units_category = 'Medium'
        else:
            predicted_units_category = 'High'

        return render_template('units_prediction_result.html',
                               flower=flower,
                               festival=festival,
                               day=day,
                               price_category=price_category,
                               predicted_units_category=predicted_units_category)

    return render_template('units_prediction.html')

if __name__ == '__main__':
    app.run(debug=True)
