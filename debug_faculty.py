#!/usr/bin/env python
"""
Debug script to check faculty field updates
Run this to verify the faculty field is working correctly
"""

import os
import sys
import django

# Setup Django
sys.path.append('c:/Users/User/Desktop/Year2/Project_S2/RoomBooking')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'room_booking_system.settings')
django.setup()

from accounts.models import User

def debug_faculty_field():
    """Debug the faculty field"""
    print("🔍 Faculty Field Debug")
    print("=" * 40)
    
    # Get first user
    user = User.objects.first()
    if not user:
        print("❌ No users found")
        return
    
    print(f"👤 User: {user.email}")
    print(f"📚 Current Faculty: '{user.faculty}'")
    print(f"🏫 Current Department: '{user.department}'")
    print(f"📄 Faculty type: {type(user.faculty)}")
    
    # Test update
    print("\n🔄 Testing faculty update...")
    user.faculty = "Faculty of Computer Science"
    user.department = "Software Engineering"
    user.save()
    
    # Refresh and check
    user.refresh_from_db()
    print(f"✅ After update - Faculty: '{user.faculty}'")
    print(f"✅ After update - Department: '{user.department}'")
    
    # Test empty faculty
    print("\n🔄 Testing empty faculty...")
    user.faculty = ""
    user.save()
    user.refresh_from_db()
    print(f"✅ Empty faculty test: '{user.faculty}' (length: {len(user.faculty)})")
    
    # Reset to test value
    user.faculty = "Test Faculty Updated"
    user.save()
    user.refresh_from_db()
    print(f"✅ Final test - Faculty: '{user.faculty}'")

if __name__ == "__main__":
    debug_faculty_field()
