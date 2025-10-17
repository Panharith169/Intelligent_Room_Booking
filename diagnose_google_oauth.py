#!/usr/bin/env python
"""
Google OAuth Diagnostic Tool
Run this to get the exact URLs you need to configure in Google Cloud Console
"""

import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'room_booking_system.settings')
django.setup()

from django.urls import reverse
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp

def diagnose_google_oauth():
    print("🔍 GOOGLE OAUTH DIAGNOSTIC REPORT")
    print("=" * 50)
    
    # Check site configuration
    try:
        site = Site.objects.get_current()
        print(f"✅ Site Domain: {site.domain}")
        print(f"✅ Site Name: {site.name}")
    except Exception as e:
        print(f"❌ Site Error: {e}")
        return
    
    # Check Google OAuth URLs
    try:
        login_url = reverse('google_login')
        callback_url = reverse('google_callback')
        
        print(f"\n🔗 DJANGO OAUTH URLS:")
        print(f"   Login Path: {login_url}")
        print(f"   Callback Path: {callback_url}")
        
        print(f"\n🌐 FULL URLS FOR GOOGLE CONSOLE:")
        print(f"   Login URL: http://{site.domain}{login_url}")
        print(f"   Callback URL: http://{site.domain}{callback_url}")
        
    except Exception as e:
        print(f"❌ URL Error: {e}")
        return
    
    # Check Social App configuration
    try:
        google_apps = SocialApp.objects.filter(provider='google')
        if google_apps.exists():
            app = google_apps.first()
            print(f"\n📱 GOOGLE SOCIAL APP:")
            print(f"   Provider: {app.provider}")
            print(f"   Name: {app.name}")
            print(f"   Client ID: {app.client_id[:20]}..." if app.client_id else "   Client ID: NOT SET")
            print(f"   Secret: {'SET' if app.secret else 'NOT SET'}")
            print(f"   Sites: {[s.domain for s in app.sites.all()]}")
        else:
            print(f"\n❌ NO GOOGLE SOCIAL APP FOUND")
            print("   Create one in Django admin: /admin/socialaccount/socialapp/")
            
    except Exception as e:
        print(f"❌ Social App Error: {e}")
    
    print(f"\n📋 COPY THESE EXACT URLS TO GOOGLE CLOUD CONSOLE:")
    print(f"   http://{site.domain}{callback_url}")
    print(f"   http://localhost:8000{callback_url}")
    
    print(f"\n🔧 TROUBLESHOOTING:")
    print(f"   1. Use EXACT URLs above in Google Console")
    print(f"   2. Include trailing slash /")
    print(f"   3. Use http:// not https:// for local development")
    print(f"   4. Wait 5-10 minutes after Google Console changes")
    print(f"   5. Clear browser cache or use incognito mode")

if __name__ == "__main__":
    diagnose_google_oauth()
