from flask import Flask, render_template
from flask_bootstrap import Bootstrap5
from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField, SubmitField, DateField, IntegerField, SelectField
from wtforms.validators import DataRequired, Optional
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
csrf = CSRFProtect(app)
Bootstrap5(app)

URL = os.getenv('URL')
API_KEY = os.getenv('API_KEY')

class RequestForm(FlaskForm):
    symbols = StringField('Symbols', validators=[DataRequired(message= "Stock Symbol is required. Separate multiple symbols with commas.")], render_kw = {"placeholder": "e.g. AAPL, MSFT"})
    sort = SelectField('Sort', choices=[('asc', 'Ascending'), ('desc', 'Descending')], validators=[Optional()])
    date_from = DateField('Date From', format='%Y-%m-%d', validators=[Optional()])
    date_to = DateField('Date To', format='%Y-%m-%d', validators=[Optional()])
    limit  = IntegerField('Limit', validators=[Optional()], render_kw = {"placeholder": "Limit default is 100."})
    offset = IntegerField('Offset', validators=[Optional()], render_kw = {"placeholder": "Number of previous records to skip. Default 0."})
    submit = SubmitField('Submit')



def fetch_data(symbols, sort=None, date_from=None, date_to=None, limit=None, offset=None):
    symbols = ",".join(s.strip() for s in symbols.upper().split(","))  # Remove spaces and convert to uppercase
    params = {
    "access_key": API_KEY,
    "symbols": symbols, 
    "sort": sort,
    "date_from": date_from.strftime('%Y-%m-%d') if date_from else None,
    "date_to": date_to.strftime('%Y-%m-%d') if date_to else None,
    "limit": limit,
    "offset": offset
    }
    
    params = {k: v for k, v in params.items() if v is not None}

    try:
        response = requests.get(URL, params=params)
        response.raise_for_status()
        response_data = response.json()
        pagination = response_data.get('pagination', {})
        print(f"Pagination Info: {pagination}")
        records = response_data.get('data', [])
        print(f"Fetched {len(records)} records.")
        return pagination, records
    except Exception as e:
        print(f"Error fetching data: {e}")
        response_data = None
        return None, None
    
    
@app.route('/', methods=['GET', 'POST'])
def index():
    form = RequestForm()
    pagination = None
    grouped = {}
    if form.validate_on_submit():
        symbols = form.symbols.data
        sort = form.sort.data
        date_from = form.date_from.data
        date_to = form.date_to.data
        limit = form.limit.data
        offset = form.offset.data
        
        # Redirect to the results page with the form data as query parameters
        pagination, records = fetch_data(symbols=symbols, sort=sort, date_from=date_from, date_to=date_to, limit=limit, offset=offset)
        if records is not None:
            for record in records:
                symbol = record.get('symbol')
                if symbol not in grouped:
                    grouped[symbol] = []
                grouped[symbol].append(record)
    
    return render_template('index.html', form=form, grouped=grouped)
    
if __name__ == '__main__':
    app.run(debug=True)