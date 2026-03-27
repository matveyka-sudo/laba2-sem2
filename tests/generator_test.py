import pytest
from src.generator import Generator


def test_generate():
    '''тесты генератора'''
    generator = Generator()
    for task in generator.generator():
        assert task.description == 'description'
