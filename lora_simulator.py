import time
import random
import httpx
import math
from datetime import datetime

# The API URL (make sure your backend is running!)
API_URL = "http://127.0.0.1:8000/api"

# Simulated boats starting off the coast of Visakhapatnam
BOATS = [
    {"id": "BOAT-001", "lat": 17.6805, "lon": 83.2890, "angle": 45},
    {"id": "BOAT-003", "lat": 17.7000, "lon": 83.2500, "angle": 120},
    {"id": "BOAT-004", "lat": 17.6200, "lon": 83.3500, "angle": 200},
]

def move_coordinates(lat, lon, angle, speed=0.0005):
    """Move the boat slightly in a specific direction to simulate sailing."""
    new_lat = lat + (speed * math.cos(math.radians(angle)))
    new_lon = lon + (speed * math.sin(math.radians(angle)))
    return new_lat, new_lon

def send_location(boat, client):
    """Simulate a LoRa GPS ping from a boat."""
    boat["lat"], boat["lon"] = move_coordinates(boat["lat"], boat["lon"], boat["angle"])
    
    # Slightly change angle so they sail in curves
    boat["angle"] += random.uniform(-15, 15)
    
    payload = {
        "latitude": boat["lat"],
        "longitude": boat["lon"],
        "battery": random.randint(60, 100)
    }
    
    try:
        response = client.post(f"{API_URL}/boats/{boat['id']}/location", json=payload, timeout=2.0)
        if response.status_code == 200:
            print(f"📡 [LoRa TX] {boat['id']} -> GPS: {boat['lat']:.4f}, {boat['lon']:.4f}")
        else:
            print(f"❌ Failed to update {boat['id']}: {response.text}")
    except httpx.ConnectError:
        print("⚠️ Backend is offline! Make sure python run.py is running in another terminal.")

def trigger_sos(boat, client):
    """Simulate a fisherman pressing the SOS button."""
    payload = {
        "boat_id": boat["id"],
        "latitude": boat["lat"],
        "longitude": boat["lon"],
        "hop_count": random.randint(1, 3),
        "relayed_via": "BOAT-002" # Pretend it relayed through another boat
    }
    
    try:
        response = client.post(f"{API_URL}/sos", json=payload, timeout=2.0)
        if response.status_code == 201:
            print(f"\n🚨 [SOS ALERT] {boat['id']} pressed the button! Distress signal transmitted via LoRa mesh.\n")
    except httpx.ConnectError:
        print("⚠️ Backend is offline! Cannot send SOS.")

def main():
    print("🌊 Starting AquaSafeMesh LoRa Hardware Simulator...")
    print("Press Ctrl+C to stop.\n")
    
    # Create a single client for performance
    with httpx.Client() as client:
        tick = 0
        while True:
            # Every 3 seconds, send GPS pings for all boats
            for boat in BOATS:
                send_location(boat, client)
            
            # Every 10 seconds (approx), randomly trigger an SOS from one boat
            if tick > 0 and tick % 4 == 0:
                if random.random() < 0.4: # 40% chance to trigger SOS
                    distress_boat = random.choice(BOATS)
                    trigger_sos(distress_boat, client)
            
            tick += 1
            time.sleep(3)

if __name__ == "__main__":
    main()