import os
import sys
from dotenv import load_dotenv
from supabase import create_client, Client

# Load environment variables from .env file with absolute path
env_file = r"C:\Users\ADMIN\Documents\Placement and training\folder\.env"

# Verify the file exists
if not os.path.exists(env_file):
    print(f"ERROR: .env file not found at {env_file}", file=sys.stderr)
else:
    print(f"Loading .env from {env_file}", file=sys.stderr)
    result = load_dotenv(env_file)
    print(f"load_dotenv result: {result}", file=sys.stderr)

# Handle BOM-infected keys
supabase_url = os.getenv("SUPABASE_URL") or os.getenv("\ufeffSUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")

if not supabase_url or not supabase_key:
    raise ValueError("SUPABASE_URL and SUPABASE_KEY must be set in .env file")

supabase: Client = create_client(supabase_url, supabase_key)