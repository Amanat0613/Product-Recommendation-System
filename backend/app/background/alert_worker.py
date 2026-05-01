import threading
import time
from ..database import SessionLocal
from ..services.alert_engine import alert_engine
from ..config import settings

def run_worker():
    print("Alert worker started...")
    while True:
        try:
            db = SessionLocal()
            alert_engine.run_alert_checks(db)
            db.close()
        except Exception as e:
            print(f"Error in alert worker: {e}")
            
        time.sleep(settings.ALERT_CHECK_INTERVAL_SECONDS)

def start_alert_worker():
    worker_thread = threading.Thread(target=run_worker, daemon=True)
    worker_thread.start()
