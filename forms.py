from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SelectField, DateField, SubmitField
from wtforms.validators import DataRequired

class FlightForm(FlaskForm):
    airline = StringField('Airline', validators=[DataRequired()])
    source = StringField('Source', validators=[DataRequired()])
    destination = StringField('Destination', validators=[DataRequired()])
    total_stops = IntegerField('Total Stops', validators=[DataRequired()])
    additional_info = StringField('Additional Info', validators=[DataRequired()])
    city_1 = StringField('City 1', validators=[DataRequired()])
    dep_time_hour = IntegerField('Departure Time Hour', validators=[DataRequired()])
    dep_time_min = IntegerField('Departure Time Minute', validators=[DataRequired()])
    arrival_date = DateField('Arrival Date', format='%Y-%m-%d', validators=[DataRequired()])
    time_of_arrival_hour = IntegerField('Arrival Time Hour', validators=[DataRequired()])
    time_of_arrival_min = IntegerField('Arrival Time Minute', validators=[DataRequired()])
    date = IntegerField('Date', validators=[DataRequired()])
    month = IntegerField('Month', validators=[DataRequired()])
    travelled_hours = IntegerField('Travelled Hours', validators=[DataRequired()])
    travelled_mins = IntegerField('Travelled Minutes', validators=[DataRequired()])
    submit = SubmitField('Predict')
