from flask import Flask, render_template, request
import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from coordinator import Coordinator

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    error = None
    if request.method == 'POST':
        goal = request.form.get('goal')
        if goal:
            try:
                coord = Coordinator()
                result = coord.handle(goal)
            except Exception as e:
                error = str(e)
        else:
            error = "Please enter a goal."
        if result:
            return render_template('coordinator_result.html', result=result)
    return render_template('coordinator_form.html', error=error)

if __name__ == '__main__':
    app.run(debug=True)
