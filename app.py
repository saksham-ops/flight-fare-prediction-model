from flask import Flask, render_template
import numpy as np
import pandas as pd
import secrets
from flask_wtf.csrf import CSRFProtect
from flask_wtf import FlaskForm
from wtforms import SelectField, DateField, TimeField, SubmitField
from wtforms.validators import DataRequired
from sklearn.preprocessing import LabelEncoder
import pickle
from datetime import datetime, time, timedelta

app = Flask(__name__)
app.secret_key = secrets.token_hex(24)

# Load the pre-trained model
with open('flight_rf_model.pkl', 'rb') as modelfinal:
    loaded_model = pickle.load(modelfinal)

class FlightForm(FlaskForm):
    airline = SelectField('Airline', choices=[
        ('IndiGo', 'IndiGo'),
        ('Air India', 'Air India'),
        ('Jet Airways', 'Jet Airways'),
        ('SpiceJet', 'SpiceJet'),
        ('Multiple carriers', 'Multiple carriers'),
        ('GoAir', 'GoAir'),
        ('Vistara', 'Vistara'),
        ('Air Asia', 'Air Asia'),
        ('Vistara Premium economy', 'Vistara Premium economy'),
        ('Jet Airways Business', 'Jet Airways Business'),
        ('Multiple carriers Premium economy', 'Multiple carriers Premium economy'),
        ('Trujet', 'Trujet')
    ])
    source = SelectField('Source', choices=[
        ('Banglore', 'Banglore'),
        ('Kolkata', 'Kolkata'),
        ('Delhi', 'Delhi'),
        ('Chennai', 'Chennai'),
        ('Mumbai', 'Mumbai')
    ])
    destination = SelectField('Destination', choices=[
        ('New Delhi', 'New Delhi'),
        ('Banglore', 'Banglore'),
        ('Cochin', 'Cochin'),
        ('Kolkata', 'Kolkata'),
        ('Delhi', 'Delhi'),
        ('Hyderabad', 'Hyderabad')
    ])
    total_stops = SelectField('Total Stops', choices=[(str(i), str(i)) for i in range(5)])
    additional_info = SelectField('Additional Info', choices=[
        ('No info', 'No info'),
        ('In-flight meal not included', 'In-flight meal not included'),
        ('No check-in baggage included', 'No check-in baggage included'),
        ('1 Short layover', '1 Short layover'),
        ('No Info', 'No Info'),
        ('1 Long layover', '1 Long layover'),
        ('Change airports', 'Change airports'),
        ('Business class', 'Business class'),
        ('Red-eye flight', 'Red-eye flight'),
        ('2 Long layover', '2 Long layover')
    ])
    date_of_journey = DateField('Select Journey Date', format='%Y-%m-%d', validators=[DataRequired()])
    dep_time = TimeField('Departure Time', validators=[DataRequired()])
    arrival_date = DateField('Select Arrival Date', format='%Y-%m-%d', validators=[DataRequired()])
    time_of_arrival = TimeField('Arrival Time', validators=[DataRequired()])
    submit = SubmitField('Submit')

@app.route('/', methods=['GET', 'POST'])
def index():
    form = FlightForm()
    if form.validate_on_submit():
        arln = form.airline.data
        doj_day, doj_month = form.date_of_journey.data.day, form.date_of_journey.data.month
        aod_day, aod_month = form.arrival_date.data.day, form.arrival_date.data.month
        src, des, stops, inform = form.source.data, form.destination.data, int(form.total_stops.data), form.additional_info.data
        dep_hours, dep_minutes = form.dep_time.data.hour, form.dep_time.data.minute
        arr_hours, arr_minutes = form.time_of_arrival.data.hour, form.time_of_arrival.data.minute

        departure_datetime = datetime.combine(form.date_of_journey.data, time(dep_hours, dep_minutes))
        arrival_datetime = datetime.combine(form.arrival_date.data, time(arr_hours, arr_minutes))
        
        if arrival_datetime < departure_datetime:
            arrival_datetime += timedelta(days=1)

        duration = arrival_datetime - departure_datetime
        total_hours, total_minutes = duration.seconds // 3600, (duration.seconds % 3600) // 60

        # Encoding input
        categories = {
            "airline": ['IndiGo', 'Air India', 'Jet Airways', 'SpiceJet', 'Multiple carriers', 'GoAir', 'Vistara',
                        'Air Asia', 'Vistara Premium economy', 'Jet Airways Business', 'Multiple carriers Premium economy', 'Trujet'],
            "source": ['Banglore', 'Kolkata', 'Delhi', 'Chennai', 'Mumbai'],
            "destination": ['New Delhi', 'Banglore', 'Cochin', 'Kolkata', 'Delhi', 'Hyderabad'],
            "additional_info": ['No info', 'In-flight meal not included', 'No check-in baggage included', '1 Short layover', 'No Info',
                                '1 Long layover', 'Change airports', 'Business class', 'Red-eye flight', '2 Long layover']
        }

        label_encoders = {key: {v: i for i, v in enumerate(values)} for key, values in categories.items()}

        test_set_encoded = [
            label_encoders["airline"][arln], label_encoders["source"][src], label_encoders["destination"][des], stops,
            label_encoders["additional_info"][inform], dep_hours, dep_minutes, aod_day, arr_hours, arr_minutes,
            doj_day, doj_month, total_hours, total_minutes
        ]

        prediction = loaded_model.predict(pd.DataFrame([test_set_encoded]))[0]

        return render_template('result.html', prediction=prediction)

    return render_template('index.html', form=form)
