import sys
import os
from datetime import datetime, timedelta, date

# Ensure the app module can be found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database import Base, engine, SessionLocal
from app import models

def seed_database():
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    
    # 1. Check if we already seeded (to avoid duplicates)
    if db.query(models.Boat).first():
        print("Database already contains data. Skipping seed.")
        db.close()
        return

    print("Seeding Boats...")
    boats = [
        models.Boat(boat_id="BOAT-001", name="Sea Warrior", owner_name="Raju", phone="9876543210", latitude=17.6805, longitude=83.2890, last_seen=datetime.utcnow(), online=True, battery=85),
        models.Boat(boat_id="BOAT-002", name="Ocean Star", owner_name="Kumar", phone="9876543211", latitude=17.6500, longitude=83.3100, last_seen=datetime.utcnow() - timedelta(minutes=15), online=False, battery=60),
        models.Boat(boat_id="BOAT-003", name="Wave Rider", owner_name="Venkat", phone="9876543212", latitude=17.7000, longitude=83.2500, last_seen=datetime.utcnow(), online=True, battery=95),
        models.Boat(boat_id="BOAT-004", name="Coastal King", owner_name="Suresh", phone="9876543213", latitude=17.6200, longitude=83.3500, last_seen=datetime.utcnow(), online=True, battery=72),
    ]
    db.add_all(boats)

    print("Seeding SOS Events...")
    sos = [
        models.SOSEvent(boat_id="BOAT-002", latitude=17.6500, longitude=83.3100, status="ACTIVE", hop_count=2, relayed_via="BOAT-001"),
        models.SOSEvent(boat_id="BOAT-005", latitude=17.5000, longitude=83.4000, status="RESOLVED", hop_count=1, relayed_via="BOAT-003", resolved_at=datetime.utcnow() - timedelta(hours=2)),
    ]
    db.add_all(sos)

    print("Seeding Weather Alerts...")
    weather = [
        models.WeatherAlert(alert_type="CYCLONE", severity="DANGER", region="Visakhapatnam Coast", message_en="Cyclone warning in effect. Return to shore immediately.", message_te="తీరం వద్ద తుఫాను హెచ్చరిక. వెంటనే తిరిగి రండి.", audio_code=4, valid_until=datetime.utcnow() + timedelta(hours=24)),
        models.WeatherAlert(alert_type="WIND", severity="WARNING", region="Kakinada Coast", message_en="High winds expected (40-50 km/h) tomorrow morning.", message_te="రేపు ఉదయం బలమైన గాలులు (40-50 కి.మీ/గం) వీస్తాయి.", audio_code=3, valid_until=datetime.utcnow() + timedelta(hours=12)),
    ]
    db.add_all(weather)

    print("Seeding Fishing Zones (PFZ)...")
    today_str = date.today().isoformat()
    pfz = [
        models.FishingZone(name="Zone A (Visakhapatnam)", latitude=17.55, longitude=83.45, depth_m=60, confidence=0.88, source="INCOIS", date=today_str),
        models.FishingZone(name="Zone B (Kakinada)", latitude=16.85, longitude=82.45, depth_m=80, confidence=0.92, source="INCOIS", date=today_str),
        models.FishingZone(name="Zone C (Deep Sea)", latitude=17.10, longitude=83.00, depth_m=120, confidence=0.75, source="ML_PREDICTION", date=today_str),
    ]
    db.add_all(pfz)

    print("Seeding Market Prices...")
    market = [
        models.MarketPrice(fish_name="Pomfret", fish_name_te="గొళ్ళ", price_per_kg=450.0, market="Visakhapatnam", date=today_str, audio_code=100),
        models.MarketPrice(fish_name="Seer Fish", fish_name_te="వంజరం", price_per_kg=800.0, market="Visakhapatnam", date=today_str, audio_code=101),
        models.MarketPrice(fish_name="Mackerel", fish_name_te="కానుగ", price_per_kg=180.0, market="Kakinada", date=today_str, audio_code=102),
        models.MarketPrice(fish_name="Sardine", fish_name_te="కవ్వాలు", price_per_kg=120.0, market="Kakinada", date=today_str, audio_code=103),
    ]
    db.add_all(market)

    db.commit()
    db.close()
    print("✅ Database seeded successfully!")

if __name__ == "__main__":
    seed_database()