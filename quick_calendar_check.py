#!/usr/bin/env python
"""
Quick check after re-authentication
"""
import os
import sys
import django

# Add the project directory to Python path
sys.path.append('c:\\Users\\User\\Desktop\\Year2\\Project_S2\\RoomBooking')

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'room_booking_system.settings')
django.setup()

from django.contrib.auth import get_user_model
from allauth.socialaccount.models import SocialToken, SocialAccount
from booking.models import Booking
from booking.google_calendar import create_calendar_event_for_booking

User = get_user_model()

def quick_check():
    """Quick check after re-authentication"""
    print("🔍 Quick Calendar Access Check...")
    print("=" * 40)
    
    # Find the Google user
    google_user = User.objects.filter(email='soklenglyly@gmail.com').first()
    
    if not google_user:
        print("❌ User not found")
        return
    
    # Check for tokens
    google_accounts = SocialAccount.objects.filter(user=google_user, provider='google')
    tokens = SocialToken.objects.filter(account__in=google_accounts)
    
    if tokens.exists():
        print("✅ Google tokens found!")
        print(f"   Token count: {tokens.count()}")
        
        # Test calendar access
        from booking.google_calendar import GoogleCalendarIntegration
        calendar_integration = GoogleCalendarIntegration(google_user)
        access_token = calendar_integration.get_access_token()
        
        if access_token:
            print("✅ Calendar access token retrieved!")
            
            # Test if token works
            if calendar_integration.is_token_valid(access_token):
                print("✅ Calendar API access confirmed!")
                print("\n🎉 SUCCESS! Calendar integration is now working!")
                
                # Try to create calendar events for existing bookings
                print("\n🔄 Creating calendar events for existing bookings...")
                bookings = Booking.objects.filter(
                    user=google_user, 
                    status='confirmed'
                ).filter(
                    models.Q(google_event_id__isnull=True) | models.Q(google_event_id='')
                )
                
                for booking in bookings:
                    print(f"   📅 Creating event for booking #{booking.id}...")
                    success = create_calendar_event_for_booking(booking)
                    if success:
                        print(f"      ✅ Calendar event created!")
                    else:
                        print(f"      ❌ Failed to create event")
                        
            else:
                print("❌ Calendar API access failed")
        else:
            print("❌ Failed to get calendar access token")
    else:
        print("❌ No Google tokens found")
        print("💡 You still need to re-authenticate with calendar permissions")

if __name__ == '__main__':
    try:
        from django.db import models
        quick_check()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
