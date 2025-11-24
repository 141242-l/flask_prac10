from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello_world():
    return "Hello World!"

@app.route('/greet')
@app.route('/greet/<name>')
def greet(name=""):
    return f"Hello {name}"

def celsius_to_fahrenheit(celsius):
    return celsius * 9.0 / 5 + 32

@app.route('/f/<celsius>')
def convert_temperature(celsius):
    fahrenheit = celsius_to_fahrenheit(float(celsius))
    return f"{celsius}°C = {fahrenheit:.2f}°F"

if __name__ == '__main__':
    app.run()
