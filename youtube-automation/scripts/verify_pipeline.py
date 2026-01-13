import requests
import json
import uuid
import sys

BASE_URL = "http://localhost:8000/api/v1"

def test_pipeline_execution():
    print(f"Testing Pipeline Execution against {BASE_URL}...")
    
    # 1. Define nodes and edges for a linear flow
    # Research -> Script -> Voice -> Video -> Subtitles
    nodes = [
        {"id": "1", "type": "research", "data": {"topic": "AI Agents 2026"}, "position": {"x": 0, "y": 0}},
        {"id": "2", "type": "script", "data": {}, "position": {"x": 200, "y": 0}},
        {"id": "3", "type": "voice", "data": {}, "position": {"x": 400, "y": 0}},
        {"id": "4", "type": "video", "data": {}, "position": {"x": 600, "y": 0}},
        {"id": "5", "type": "subtitles", "data": {}, "position": {"x": 800, "y": 0}}
    ]
    
    edges = [
        {"id": "e1-2", "source": "1", "target": "2"},
        {"id": "e2-3", "source": "2", "target": "3"},
        {"id": "e3-4", "source": "3", "target": "4"},
        {"id": "e4-5", "source": "4", "target": "5"}
    ]
    
    payload = {
        "nodes": nodes,
        "edges": edges
    }
    
    try:
        response = requests.post(f"{BASE_URL}/pipeline/execute", json=payload)
        response.raise_for_status()
        data = response.json()
        print(f"[SUCCESS] Pipeline started. Job ID: {data['job_id']}")
        
        # Check status
        job_id = data['job_id']
        status_resp = requests.get(f"{BASE_URL}/orchestrator/status/{job_id}")
        status_resp.raise_for_status()
        status_data = status_resp.json()
        print(f"[SUCCESS] Job Status: {status_data['status']}")
        
    except requests.exceptions.ConnectionError:
        print("[FAIL] Could not connect to backend. Is uvicorn running?")
        print("Run: cd youtube-automation && uvicorn app.main:app --reload")
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"[FAIL] HTTP Error: {e}")
        print(f"Response: {e.response.text}")
        sys.exit(1)
    except Exception as e:
        print(f"[FAIL] Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_pipeline_execution()
