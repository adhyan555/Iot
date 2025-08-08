from flask import Flask, jsonify
import time
import os

app = Flask(__name__)

@app.route('/api/sensor')
def get_sensor_data():
    try:
        if not os.path.exists('sensor_data.txt'):
            raise FileNotFoundError
        with open('sensor_data.txt', 'r') as f:
            line = f.readline().strip()
            temp_str, hum_str = line.split()
            temperature = float(temp_str)
            humidity = int(hum_str)
        return jsonify({
            'temperature': temperature,
            'humidity': humidity,
            'timestamp': time.strftime('%Y-%m-%d %H:%M:%S')
        })
    except Exception as e:
        return jsonify({'error': 'Sensor data unavailable', 'details': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=True)