from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
import os

def check_image_gps(image_path):
    """Check if image has GPS data"""
    try:
        image = Image.open(image_path)
        exifdata = image.getexif()
        
        if not exifdata:
            return None, "No EXIF data"
        
        # Check for GPS info
        has_gps = False
        gps_info = {}
        
        for tag_id, value in exifdata.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == 'GPSInfo':
                has_gps = True
                for gps_tag_id in value:
                    gps_tag = GPSTAGS.get(gps_tag_id, gps_tag_id)
                    gps_info[gps_tag] = value[gps_tag_id]
        
        if has_gps:
            return True, gps_info
        else:
            return False, "EXIF present, but no GPS data"
            
    except Exception as e:
        return None, f"Error: {str(e)}"

# Check dataset images
dataset_paths = [
    'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/train/images_with_gps',
    'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/valid/images_with_gps',
    'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/test/images_with_gps'
]

print("=" * 70)
print("🔍 CHECKING DATASET FOR GPS METADATA")
print("=" * 70)

total_with_gps = 0
total_without_gps = 0
total_checked = 0

for dataset_path in dataset_paths:
    if not os.path.exists(dataset_path):
        continue
        
    folder_name = dataset_path.split('/')[-2]
    print(f"\n📁 Checking {folder_name} folder...")
    
    images = [f for f in os.listdir(dataset_path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))][:5]
    
    has_gps_count = 0
    no_gps_count = 0
    
    for img in images:
        img_path = os.path.join(dataset_path, img)
        has_gps, info = check_image_gps(img_path)
        
        if has_gps:
            print(f"  ✅ {img}: HAS GPS DATA")
            print(f"     GPS Info: {info}")
            has_gps_count += 1
            total_with_gps += 1
        elif has_gps is False:
            print(f"  ❌ {img}: {info}")
            no_gps_count += 1
            total_without_gps += 1
        else:
            print(f"  ⚠️ {img}: {info}")
        
        total_checked += 1
    
    print(f"\n  Summary: {has_gps_count} with GPS, {no_gps_count} without GPS (checked {len(images)} samples)")

print("\n" + "=" * 70)
print("📊 FINAL CONCLUSION:")
print("=" * 70)

if total_with_gps > 0:
    print(f"✅ YOUR DATASET HAS GPS DATA!")
    print(f"   → Found GPS in {total_with_gps}/{total_checked} images checked")
    print(f"   → GPS coordinates CAN be extracted")
    print(f"   → The GPS-enabled web app WILL WORK")
    print(f"   → You can create location-based weed maps")
else:
    print(f"❌ YOUR DATASET DOES NOT HAVE GPS DATA")
    print(f"   → Checked {total_checked} images - NONE have GPS metadata")
    print(f"   → Images lack GPS information (EXIF)")
    print(f"   → GPS features WON'T work automatically with this dataset")
    print(f"\n💡 SOLUTIONS:")
    print(f"   1. ✨ Use browser geolocation (get GPS when uploading)")
    print(f"   2. 📍 Add manual GPS input fields in web app")
    print(f"   3. 📷 Use GPS-enabled camera/drone for new captures")
    print(f"   4. 🗺️ Define field boundaries and calculate positions")
    print(f"   5. 📱 Use mobile device GPS when taking photos")

print("=" * 70)
