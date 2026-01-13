import sys
import os
from pathlib import Path

# Add project root to python path
project_root = Path(__file__).parent / "youtube-automation"
sys.path.append(str(project_root))

try:
    print("Checking imports...")
    from app.main import app
    from app.core.config import settings
    from app.core.celery_app import celery_app
    from app.services.factory import AgentFactory
    
    print(f"Project Name: {settings.PROJECT_NAME}")
    print(f"Mode: {'MOCK' if settings.USE_MOCK else 'REAL'}")
    
    # Test Factory
    research_service = AgentFactory.get_research_service()
    print(f"Research Service: {type(research_service).__name__}")
    
    print("\n[OK] Verification Successful!")
except Exception as e:
    print(f"\n[FAIL] Verification Failed: {e}")
    sys.exit(1)

