
from fastapi import APIRouter

from services.scheduler_service import (
    get_scheduler_status
)


router = APIRouter(

    prefix="/api/scheduler",

    tags=["News Scheduler"]
)


@router.get("/status")
def scheduler_status():

    return get_scheduler_status()
