import piexif
import os

# Test GPS extraction
test_image = 'C:/Users/shivamkataria/Downloads/data_a1.v5i.yolov5pytorch/test/images_with_gps/PWYUSanJCJFLBRACDhLX_png_jpg.rf.56dd86a508b9dc7f3dd36dcac6f41e7d.jpg'

print("Testing GPS extraction...")
print("=" * 60)

try:
    exif_dict = piexif.load(test_image)
    
    print(f"EXIF keys found: {exif_dict.keys()}")
    
    if 'GPS' in exif_dict and exif_dict['GPS']:
        gps_ifd = exif_dict['GPS']
        print(f"\n✅ GPS data found!")
        print(f"GPS keys: {gps_ifd.keys()}")
        
        # Extract coordinates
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
        
        print(f"\n📍 Coordinates:")
        print(f"   Latitude: {lat:.6f}°")
        print(f"   Longitude: {lon:.6f}°")
        print(f"   Altitude: {altitude:.2f} m")
        
        print(f"\n✅ GPS extraction function is WORKING!")
        
    else:
        print("❌ No GPS data found in image")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("=" * 60)
