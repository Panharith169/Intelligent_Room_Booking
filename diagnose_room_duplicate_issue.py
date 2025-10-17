#!/usr/bin/env python3
"""
Diagnostic script to check room number constraints and test duplicate creation
"""
import os
import sys
import django

# Add the project directory to Python path
project_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(project_dir)

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'room_booking_system.settings')
django.setup()

from booking.models import Room
from booking.forms import RoomForm
from django.db import connection

def check_database_constraints():
    print("🔍 Checking Database Constraints for Room Model")
    print("=" * 60)
    
    # Check current table structure
    with connection.cursor() as cursor:
        cursor.execute("DESCRIBE rooms;")
        columns = cursor.fetchall()
        
        print("📋 Current rooms table structure:")
        for column in columns:
            print(f"   {column[0]}: {column[1]} - {column[2]} - {column[3]} - {column[4]} - {column[5]}")
    
    # Check for indexes and constraints
    with connection.cursor() as cursor:
        cursor.execute("SHOW INDEX FROM rooms;")
        indexes = cursor.fetchall()
        
        print("\n📋 Current indexes on rooms table:")
        for index in indexes:
            print(f"   {index[2]}: {index[4]} - Unique: {index[1] == 0}")
    
    print("\n" + "=" * 60)

def test_duplicate_room_creation():
    print("🧪 Testing Duplicate Room Number Creation")
    print("=" * 60)
    
    # Check existing rooms with same room number
    test_room_number = "BUILDING B"
    existing_rooms = Room.objects.filter(room_number=test_room_number)
    
    print(f"📊 Current rooms with number '{test_room_number}': {existing_rooms.count()}")
    for room in existing_rooms:
        print(f"   - ID: {room.id}, Name: {room.name}, Image: {room.image}")
    
    # Test form validation
    print(f"\n🧪 Testing form validation for duplicate room number '{test_room_number}'...")
    
    form_data = {
        'name': 'Test Conference Room',
        'room_number': test_room_number,
        'building_name': 'B',
        'building_type': 'main', 
        'room_type': 'conference',
        'capacity': 20,
        'description': 'Test room with duplicate number',
        'equipment': 'Projector, Whiteboard',
        'is_available': True
    }
    
    # Test form without image
    form = RoomForm(data=form_data)
    print(f"✅ Form valid without image: {form.is_valid()}")
    if not form.is_valid():
        print(f"❌ Form errors: {form.errors}")
    
    # Test if we can actually create the room
    if form.is_valid():
        try:
            # Don't actually save, just test
            room = form.save(commit=False)
            print(f"✅ Room object created successfully: {room.name} - {room.room_number}")
        except Exception as e:
            print(f"❌ Error creating room object: {e}")
    
    print("\n" + "=" * 60)

def test_room_with_image():
    print("🖼️ Testing Room Creation with Image")
    print("=" * 60)
    
    # Create a mock uploaded file
    from django.core.files.uploadedfile import SimpleUploadedFile
    
    # Create a simple test image file
    image_content = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\tpHYs\x00\x00\x0b\x13\x00\x00\x0b\x13\x01\x00\x9a\x9c\x18\x00\x00\x00\x12IDATx\x9cc```bPPP\x00\x02D\x00\x00\x00\x03\x00\x01\x97\x19\x9f\x88\x00\x00\x00\x00IEND\xaeB`\x82'
    
    test_image = SimpleUploadedFile(
        name='test_room.png',
        content=image_content,
        content_type='image/png'
    )
    
    form_data = {
        'name': 'Test Room with Image',
        'room_number': 'BUILDING B',  # Using same room number
        'building_name': 'B',
        'building_type': 'main', 
        'room_type': 'conference',
        'capacity': 25,
        'description': 'Test room with duplicate number and image',
        'equipment': 'Projector, Screen',
        'is_available': True
    }
    
    form = RoomForm(data=form_data, files={'image': test_image})
    print(f"✅ Form valid with image: {form.is_valid()}")
    if not form.is_valid():
        print(f"❌ Form errors: {form.errors}")
        
        # Check specific field errors
        for field, errors in form.errors.items():
            print(f"   {field}: {errors}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    check_database_constraints()
    test_duplicate_room_creation()
    test_room_with_image()
    
    print("🎯 Diagnosis Complete!")
    print("\n💡 Key Points:")
    print("   1. Check if unique constraints exist on room_number")
    print("   2. Verify form validation allows duplicates")
    print("   3. Test actual room creation with duplicate numbers")
    print("   4. Confirm image upload works with duplicates")
