import os
import random
from PIL import Image
import piexif
from pathlib import Path

def decimal_to_dms(decimal):
    """Convert decimal degrees to degrees, minutes, seconds format"""
    degrees = int(abs(decimal))
    minutes = int((abs(decimal) - degrees) * 60)
    seconds = ((abs(decimal) - degrees) * 60 - minutes) * 60
    return ((degrees, 1), (minutes, 1), (int(seconds * 100), 100))

def add_gps_to_image(image_path, latitude, longitude, altitude, output_path):
    """Add GPS EXIF data to an image"""
    try:
        img = Image.open(image_path)
        
        # Create GPS IFD
        gps_ifd = {
            piexif.GPSIFD.GPSLatitudeRef: 'N' if latitude >= 0 else 'S',
            piexif.GPSIFD.GPSLatitude: decimal_to_dms(latitude),
            piexif.GPSIFD.GPSLongitudeRef: 'E' if longitude >= 0 else 'W',
            piexif.GPSIFD.GPSLongitude: decimal_to_dms(longitude),
            piexif.GPSIFD.GPSAltitude: (int(altitude * 100), 100),
            piexif.GPSIFD.GPSAltitudeRef: 0,
        }
        
        # Create EXIF data
        exif_dict = {"GPS": gps_ifd}
        exif_bytes = piexif.dump(exif_dict)
        
        # Save image with GPS data
        img.save(output_path, exif=exif_bytes, quality=95)
        return True
        
    except Exception as e:
        print(f"  ❌ Error processing {os.path.basename(image_path)}: {e}")
        return False

def generate_field_coordinates(center_lat, center_lon, num_points, field_size_km=2.0):
    """Generate random coordinates within a field boundary"""
    coordinates = []
    
    for i in range(num_points):
        # Random offset in km (roughly 0.01 degree = 1km)
        # 1 degree latitude ≈ 111km
        # 1 degree longitude ≈ 85-111km depending on latitude
        lat_offset = random.uniform(-field_size_km/111, field_size_km/111)
        lon_offset = random.uniform(-field_size_km/85, field_size_km/85)
        
        lat = center_lat + lat_offset
        lon = center_lon + lon_offset
        
        coordinates.append((lat, lon))
    
    return coordinates

# ============================================
# CONFIGURATION - CHOOSE YOUR FARM LOCATION
# ============================================

# Example farm locations around the world
FARM_LOCATIONS = {
    'iowa_usa': (41.878, -93.097),           # Iowa, USA - Corn Belt
    'punjab_india': (30.733, 76.779),        # Punjab, India - Agriculture Hub
    'mato_grosso_brazil': (-15.601, -56.097), # Mato Grosso, Brazil - Soybean
    'central_valley_ca': (36.746, -119.772),  # California Central Valley, USA
    'castilla_spain': (41.652, -4.724),      # Castilla y León, Spain
    'queensland_australia': (-27.470, 153.025), # Queensland, Australia
}

# ============================================
# SELECT YOUR FARM LOCATION HERE
# ============================================
FARM_CENTER = FARM_LOCATIONS['iowa_usa']  # 👈 Change this to match your region!
FIELD_SIZE_KM = 2.0  # Size of field in kilometers (adjust as needed)

# ============================================
# PROCESS IMAGES
# ============================================

dataset_folders = [
    'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/train/images',
    'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/valid/images',
    'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/test/images'
]

print("=" * 70)
print("🌾 ADDING GPS COORDINATES TO AGRICULTURAL IMAGES")
print("=" * 70)
print(f"\n📍 Farm Center Location:")
print(f"   Latitude:  {FARM_CENTER[0]}°")
print(f"   Longitude: {FARM_CENTER[1]}°")
print(f"📏 Field Size: {FIELD_SIZE_KM} km × {FIELD_SIZE_KM} km")
print(f"🔗 Google Maps: https://www.google.com/maps?q={FARM_CENTER[0]},{FARM_CENTER[1]}")
print("=" * 70)

total_processed = 0
total_failed = 0

for folder in dataset_folders:
    if not os.path.exists(folder):
        print(f"\n⚠️ Folder not found: {folder}")
        continue
    
    folder_name = Path(folder).parent.name
    print(f"\n📁 Processing {folder_name} folder...")
    
    # Get all images
    images = [f for f in os.listdir(folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not images:
        print(f"  ⚠️ No images found")
        continue
    
    print(f"  Found {len(images)} images")
    
    # Generate coordinates for all images
    print(f"  📍 Generating GPS coordinates within {FIELD_SIZE_KM}km field...")
    coordinates = generate_field_coordinates(
        FARM_CENTER[0], 
        FARM_CENTER[1], 
        len(images),
        FIELD_SIZE_KM
    )
    
    # Create output folder
    output_folder = folder.replace('/images', '/images_with_gps')
    os.makedirs(output_folder, exist_ok=True)
    
    print(f"  💾 Saving GPS-enabled images to: {output_folder}")
    print(f"  Processing...")
    
    # Process each image
    success_count = 0
    for i, img_name in enumerate(images):
        img_path = os.path.join(folder, img_name)
        lat, lon = coordinates[i]
        altitude = random.uniform(50, 150)  # Random altitude 50-150m
        
        output_path = os.path.join(output_folder, img_name)
        
        if add_gps_to_image(img_path, lat, lon, altitude, output_path):
            success_count += 1
            total_processed += 1
        else:
            total_failed += 1
        
        # Progress indicator
        if (i + 1) % 50 == 0:
            print(f"    Progress: {i + 1}/{len(images)} images...")
    
    print(f"  ✅ Completed: {success_count}/{len(images)} images successfully processed")

print("\n" + "=" * 70)
print(f"🎉 SUCCESS!")
print("=" * 70)
print(f"✅ Total images processed: {total_processed}")
if total_failed > 0:
    print(f"⚠️  Failed: {total_failed}")
print("=" * 70)

print("\n📂 GPS-enabled images saved to:")
for folder in dataset_folders:
    gps_folder = folder.replace('/images', '/images_with_gps')
    if os.path.exists(gps_folder):
        image_count = len([f for f in os.listdir(gps_folder) if f.lower().endswith(('.jpg', '.jpeg', '.png'))])
        print(f"   • {gps_folder} ({image_count} images)")

print("\n" + "=" * 70)
print("💡 NEXT STEPS:")
print("=" * 70)
print("1. ✅ Verify GPS data:")
print("   python check_gps.py")
print("\n2. 📝 Update your data.yaml file to use new folders:")
print("   train: ../data_a1.v5i.yolov5pytorch/train/images_with_gps")
print("   val: ../data_a1.v5i.yolov5pytorch/valid/images_with_gps")
print("\n3. 🌐 Use GPS-enabled web app to see location data!")
print("=" * 70)
