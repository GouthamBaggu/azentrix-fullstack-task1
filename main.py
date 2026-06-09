from apscheduler.schedulers.blocking import BlockingScheduler

from etl_pipeline import run_pipeline

scheduler = BlockingScheduler()

scheduler.add_job(
    run_pipeline,
    'interval',
    hours=24
)

print("Scheduler started...")

scheduler.start()