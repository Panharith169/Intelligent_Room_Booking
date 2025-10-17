#!/usr/bin/env python
"""
Setup Django for Public Google OAuth Deployment
"""
import os
import sys
import django

# Add the project directory to Python path
sys.path.append('c:\\Users\\User\\Desktop\\Year2\\Project_S2\\RoomBooking')

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'room_booking_system.settings')
django.setup()

from allauth.socialaccount.models import SocialApp
from django.contrib.sites.models import Site

def setup_django_for_deployment():
    """Setup Django sites and OAuth for production deployment"""
    print("🔧 Setting up Django for Public Deployment")
    print("=" * 50)
    
    # Get Google OAuth app
    try:
        google_app = SocialApp.objects.get(provider='google')
        print(f"✅ Found Google OAuth app: {google_app.name}")
    except SocialApp.DoesNotExist:
        print("❌ No Google OAuth app found - create one first!")
        return
    
    # Show current sites
    print("\n📍 Current Sites:")
    current_sites = list(google_app.sites.all())
    for site in current_sites:
        print(f"   • {site.domain} ({site.name})")
    
    print("\n🌐 Adding Production Sites...")
    
    # Common production domains for room booking
    production_domains = [
        ('your-app.railway.app', 'Railway Production'),
        ('your-app.render.com', 'Render Production'),
        ('your-app.herokuapp.com', 'Heroku Production'),
        ('your-domain.com', 'Custom Domain'),
    ]
    
    for domain, name in production_domains:
        # Create site if it doesn't exist
        site, created = Site.objects.get_or_create(
            domain=domain,
            defaults={'name': name}
        )
        
        # Add to Google OAuth app
        if site not in google_app.sites.all():
            google_app.sites.add(site)
            status = "✅ Added"
        else:
            status = "ℹ️ Already exists"
        
        print(f"   {status}: {domain}")
    
    print(f"\n📱 Google OAuth app now supports {google_app.sites.count()} sites")
    
    print("\n🔧 **Manual Steps in Google Cloud Console:**")
    print("=" * 50)
    
    print("1. Go to: https://console.cloud.google.com/apis/credentials/consent")
    print("2. Set User Type: External")
    print("3. Click 'PUBLISH APP' (for unlimited users)")
    print("4. Add authorized domains:")
    for domain, _ in production_domains:
        if not domain.startswith('your-'):
            root_domain = '.'.join(domain.split('.')[-2:])  # Get root domain
            print(f"   • {root_domain}")
    
    print("\n5. Go to: https://console.cloud.google.com/apis/credentials")
    print(f"6. Edit OAuth client: {google_app.client_id}")
    print("7. Add Authorized redirect URIs:")
    for domain, _ in production_domains:
        print(f"   • https://{domain}/accounts/google/login/callback/")
    
    print("\n🎯 **When You Deploy:**")
    print("=" * 50)
    print("1. Replace 'your-app' with your actual app name")
    print("2. Replace 'your-domain.com' with your actual domain")
    print("3. Update ALLOWED_HOSTS in settings.py")
    print("4. Set DEBUG = False for production")
    print("5. Use HTTPS (required for Google OAuth)")
    
    print("\n✅ **Result: Anyone can sign in with Google!**")

if __name__ == '__main__':
    setup_django_for_deployment()
