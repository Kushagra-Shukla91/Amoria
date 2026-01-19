from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

def get_data(sheet_name):
    try:
        # Reads the specific tab from your excel
        df = pd.read_excel('database.xlsx', sheet_name=sheet_name)
        return df.to_dict(orient='records')
    except Exception as e:
        print(f"Error loading {sheet_name}: {e}")
        return []

@app.route('/')
def home():
    # Only takes the first row of the Home tab
    data = get_data('Home')
    content = data[0] if data else {}
    return render_template('index.html', content=content)

@app.route('/occasions')
def occasions():
    items = get_data('Occasions')
    return render_template('occasions.html', occasions=items)

@app.route('/builder')
def builder():
    all_items = get_data('Hamper_Builder')
    # Automatically sorts items into steps based on the 'Category' column
    baskets = [i for i in all_items if i.get('Category') == 'Basket']
    candles = [i for i in all_items if i.get('Category') == 'Candle']
    goodies = [i for i in all_items if i.get('Category') == 'Goodie']
    return render_template('builder.html', baskets=baskets, candles=candles, goodies=goodies)

@app.route('/contact')
def contact():
    data = get_data('Contact_us')
    info = data[0] if data else {}
    return render_template('contact.html', info=info)

if __name__ == '__main__':
    app.run(debug=True)