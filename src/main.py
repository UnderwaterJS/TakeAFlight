import asyncio
import logging
from datasource.database import init_db
from di.container import Container
from fastapi import FastAPI
from web.route import build_router

def create_app():
    init_db()
    cntr = Container()
    app = FastAPI()
    app.include_router(build_router(cntr.clr))
    return app

app = create_app()