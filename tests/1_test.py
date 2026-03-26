import pytest
from datetime import datetime
from src.models import Task


class Test:
    def test(self):
        test_task=Task(id=1, description='description',priority=1,status=True,time=datetime(2023, 10, 27, 15, 0, 0),readiness_to_perform=True)

