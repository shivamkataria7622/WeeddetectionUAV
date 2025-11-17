from flask import Flask, render_template, request, send_from_directory, jsonify
import os
from pathlib import Path
import torch
from detect import run
import shutil
import piexif

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
RESULT_FOLDER = 'runs/detect/web'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def extract_gps(image_path):
    """Extract GPS coordinates from image EXIF data"""
    try:
        exif_dict = piexif.load(image_path)
        
        if 'GPS' not in exif_dict or not exif_dict['GPS']:
            return None
        
        gps_ifd = exif_dict['GPS']
        
        def dms_to_decimal(dms, ref):
            degrees = dms[0][0] / dms[0][1]
            minutes = dms[1][0] / dms[1][1] / 60.0
            seconds = dms[2][0] / dms[2][1] / 3600.0
            decimal = degrees + minutes + seconds
            if ref in ['S', 'W']:
                decimal = -decimal
            return decimal
        
        lat = dms_to_decimal(gps_ifd[piexif.GPSIFD.GPSLatitude], 
                            gps_ifd[piexif.GPSIFD.GPSLatitudeRef].decode())
        lon = dms_to_decimal(gps_ifd[piexif.GPSIFD.GPSLongitude], 
                            gps_ifd[piexif.GPSIFD.GPSLongitudeRef].decode())
        
        alt = gps_ifd.get(piexif.GPSIFD.GPSAltitude, (0, 1))
        altitude = alt[0] / alt[1]
        
        return {
            'latitude': round(lat, 6),
            'longitude': round(lon, 6),
            'altitude': round(altitude, 2)
        }
    except:
        return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Save uploaded file
    filepath = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(filepath)
    
    # Extract GPS coordinates
    gps_data = extract_gps(filepath)
    
    try:
        # Run detection
        run(
            weights='runs/train/rice_weed_model/weights/best.pt',
            source=filepath,
            imgsz=[640, 640],
            conf_thres=0.25,
            device='0',
            project='runs/detect',
            name='web',
            exist_ok=True,
            save_txt=False,
            save_conf=False,
            nosave=False
        )
        
        # Get result image
        result_path = os.path.join('runs', 'detect', 'web', file.filename)
        
        if os.path.exists(result_path):
            # Return result with GPS data
            response = {
                'result_image': f'/results/{file.filename}',
                'gps': gps_data
            }
            return jsonify(response)
        else:
            return jsonify({'error': 'Detection failed'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/results/<filename>')
def results(filename):
    return send_from_directory(os.path.join('runs', 'detect', 'web'), filename)

if __name__ == '__main__':
    print("=" * 60)
    print("🌾 AgriWeedDetection Web App Starting...")
    print("=" * 60)
    print("📍 Open your browser and go to: http://localhost:5000")
    print("=" * 60)
    app.run(debug=True, host='0.0.0.0', port=5000)
