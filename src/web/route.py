from fastapi import APIRouter
from fastapi.responses import JSONResponse
from web.controller import Controller
from web.models import WCriterias

def build_router(clr: Controller) -> APIRouter:
    router = APIRouter()

    @router.post("/tours/search")
    def find_tours(crits: WCriterias):
        tours, status = clr.search(crits.model_dump())
        return JSONResponse(content=tours, status_code=status)

    return router