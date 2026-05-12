# main.py
# Scheduler to run all jobs

import schedule
import time
from research import research_job
from content import content_job
from publisher import publish_job
from analytics import analytics_job

schedule.every().day.at("08:00").do(research_job)
schedule.every().day.at("09:00").do(content_job)
schedule.every().day.at("10:00").do(publish_job)
schedule.every().monday.do(analytics_job)

if __name__ == "__main__":
    while True:
        schedule.run_pending()
        time.sleep(60)
