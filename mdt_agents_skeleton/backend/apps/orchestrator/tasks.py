
from celery import shared_task
from .state import start_case

@shared_task
def start_case_task(case_id: str):
    return [m.model_dump(by_alias=True) for m in start_case(case_id)]
