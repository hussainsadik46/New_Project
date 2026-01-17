
@app.route('/')
def hello():
    day_of_week = datetime.now().strftime('%A')
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M')

    return render_template('index.html', day_of_week=day_of_week, current_time=current_time)

@app.route('/submit', methods=['post'])
def submit():
   form_data = dict(request.form)
   collections.insert_one(form_data)
   return 'Form submitted successfully!'

@app.route('/view')
def view():
    data = collections.find()
    data = list(data)
    for item in data:
     print(item)
     del item['_id']

    data = {
     'data': data
     }
    
    return data

    
if __name__ == '__main__':
    app.run(debug=True)