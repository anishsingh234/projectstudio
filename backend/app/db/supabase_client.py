from supabase import create_client, Client
from backend.app.config import settings

supabase: Client = create_client(settings.supabase_url, settings.supabase_key)