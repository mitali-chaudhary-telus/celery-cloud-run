from flask import Flask, jsonify, request
from app.tasks import sample_task, process_data
import uuid

app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({"status": "healthy"}), 200

@app.route('/tasks/sample', methods=['POST'])
def create_sample_task():
    data = request.get_json() or {}
    duration = data.get('duration', 10)
    task_id = str(uuid.uuid4())
    
    # Enqueue the task
    task = sample_task.delay(task_id, duration)
    
    return jsonify({
        "task_id": task_id,
        "status": "enqueued",
        "duration": duration
    }), 202

@app.route('/tasks/process', methods=['POST'])
def create_process_task():
    data = request.get_json() or {}
    input_data = data.get('data', 'default_data')
    
    # Enqueue the task
    task = process_data.delay(input_data)
    
    return jsonify({
        "status": "enqueued",
        "data": input_data
    }), 202

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))