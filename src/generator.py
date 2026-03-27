from datetime import datetime
from typing import Iterable, Any
from src.models import Task

class Generator:
    def generator(self)->Iterable[Any]:
        '''функция генерирующая задачи'''
        for i in range(1,10):
            task = Task(id=i,description="description",priority=i,status=True,time=datetime(2026,3,22,22,20,0),readiness_to_perform=True)
            yield task

