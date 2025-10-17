#!/usr/bin/env python
"""
Debug and Fix Google Calendar Token Issue
"""
import os
import sys
import django

# Add the project directory to Python path
sys.path.append('c:\\Users\\User\\Desktop\\Year2\\Project_S2\\RoomBooking')

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'room_booking_system.settings')
django.setup()

from allauth.socialaccount.models import SocialToken, SocialAccount
from django.contrib.auth import get_user_model

User = get_user_model()

def debug_token_issue():
    print("🔍 DEBUGGING GOOGLE CALENDAR TOKEN ISSUE")
    print("=" * 50)
    
    try:
        # Find your user
        user = User.objects.get(email='soklenglyly@gmail.com')
        print(f"✅ Found user: {user.email}")
        
        # Check social accounts
        social_accounts = SocialAccount.objects.filter(user=user, provider='google')
        print(f"📱 Google accounts found: {social_accounts.count()}")
        
        for account in social_accounts:
            print(f"   Account ID: {account.uid}")
            print(f"   Extra data: {account.extra_data}")
            
            # Check tokens for this account
            tokens = SocialToken.objects.filter(account=account)
            print(f"   Tokens found: {tokens.count()}")
            
            for token in tokens:
                print(f"   Token ID: {token.id}")
                print(f"   App: {token.app}")
                print(f"   Token length: {len(token.token) if token.token else 0}")
                print(f"   Expires: {token.expires_at}")
                
                # Check if token is valid
                if token.token:
                    print("   ✅ Access token exists")
                else:
                    print("   ❌ No access token")
                    
                if hasattr(token, 'token_secret') and token.token_secret:
                    print("   ✅ Refresh token exists")
                else:
                    print("   ❌ No refresh token")
        
        if not social_accounts.exists():
            print("❌ No Google accounts found")
            print("🔧 Solution: Re-login with Google")
            
        elif not any(SocialToken.objects.filter(account=acc).exists() for acc in social_accounts):
            print("❌ No tokens found for any Google account")
            print("🔧 Solution: Re-login to get fresh tokens")
            
        print("\n🔧 FIXES TO TRY:")
        print("1. Logout: http://127.0.0.1:8000/accounts/logout/")
        print("2. Clear browser data completely")
        print("3. Re-login: http://127.0.0.1:8000/accounts/login/")
        print("4. Make sure to accept calendar permissions")
        print("5. Enable Google Calendar API in Google Cloud Console")
        
    except User.DoesNotExist:
        print("❌ User not found")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == '__main__':
    debug_token_issue()
