"""The tutor must receive the lesson the student is reading."""

import json

import pytest

from tutor.engine.context import (
    _CURRICULUM_DIR,
    _load_exercise_context,
    build_context,
    load_lesson_content,
)

_MANIFEST = json.loads((_CURRICULUM_DIR / "manifest.json").read_text(encoding="utf-8"))
_LESSONS = [
    (lesson["id"], lesson["content_file"])
    for phase in _MANIFEST["phases"]
    for lesson in phase["lessons"]
]


@pytest.mark.parametrize("lesson_id,content_file", _LESSONS)
def test_every_lesson_loads_from_the_web_id(lesson_id, content_file):
    """The web app sends "phase-02--lesson-01"; the manifest uses a slash."""
    expected = (_CURRICULUM_DIR / content_file).read_text(encoding="utf-8")
    assert expected.strip()
    assert load_lesson_content(lesson_id.replace("/", "--")) == expected
    assert load_lesson_content(lesson_id) == expected


def test_unknown_lesson_returns_empty():
    assert load_lesson_content("phase-99--lesson-99") == ""


def test_exercise_context_loads_from_the_web_id():
    assert "celsius_to_fahrenheit" in _load_exercise_context("phase-02--lesson-01")


@pytest.mark.asyncio
async def test_prompt_contains_lesson_and_roadmap():
    system, _ = await build_context("phase-03--lesson-03", model_context_length=8192)
    assert "Hallucinations" in system
    assert "=== Roadmap ===" in system
