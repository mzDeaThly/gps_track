from flask import Flask, request, jsonify, render_template
import json
import os

app = Flask(__name__)

DATA_FILE = 'gps_data.json'

# สร้างไฟล์ถ้ายังไม่มี
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w') as f:
        json.dump([], f)

def read_data():
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def write_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/api/save-gps', methods=['POST'])
def save_gps():
    data = request.json
    logs = read_data()
    logs.append(data)
    write_data(logs)
    return jsonify({'status': 'ok'})

@app.route('/api/update-entry', methods=['POST'])
def update_entry():
    updated_entry = request.json
    logs = read_data()
    for i, entry in enumerate(logs):
        if entry['timestamp'] == updated_entry['timestamp']:
            logs[i].update({
                'name': updated_entry.get('name', logs[i].get('name')),
                'phone': updated_entry.get('phone', logs[i].get('phone'))
            })
            write_data(logs)
            return jsonify({'status': 'success', 'message': 'อัปเดตข้อมูลสำเร็จ'})
    return jsonify({'status': 'fail', 'message': 'ไม่พบข้อมูลที่ต้องการแก้ไข'}), 404

@app.route('/dashboard')
def dashboard():
    logs = read_data()
    # เรียงข้อมูลจากล่าสุดไปเก่าสุด
    logs = sorted(logs, key=lambda x: x['timestamp'], reverse=True)
    return render_template('dashboard.html', logs=logs)

@app.route('/track.html')
def track():
    return render_template('track.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
