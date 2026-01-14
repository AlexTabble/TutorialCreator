# tests/test_question.py
import pytest
from pathlib import Path
from unittest.mock import Mock, patch, MagicMock

from tutorialcreator.question import Question
from tutorialcreator.loader import Loader

# ----------------------------
# Fixtures
# ----------------------------

@pytest.fixture
def dummy_loader():
    loader = Mock(spec=Loader)
    loader.compute.return_value = {"computed_value": 42}
    return loader

@pytest.fixture
def question_template_file(tmp_path):
    # create a dummy Jinja2 template file for testing
    template_file = tmp_path / "question_template.qmd"
    template_file.write_text("Question with param: {{ n }}, computed: {{ computed_value }}")
    return template_file

@pytest.fixture
def memo_template_file(tmp_path):
    template_file = tmp_path / "memo_template.qmd"
    template_file.write_text("Memo with param: {{ n }}, computed: {{ computed_value }}")
    return template_file

@pytest.fixture
def question(dummy_loader, question_template_file, memo_template_file):
    return Question(
        id="Q1",
        question_template_path=str(question_template_file),
        memo_template_path=str(memo_template_file),
        loader=dummy_loader,
    )

# ----------------------------
# Tests
# ----------------------------

def test_bind_params_sets_params_and_computed(question, dummy_loader):
    params = {"n": 10}
    question.bind_params(params)

    # Should store params
    assert question.params == params
    # Should call loader.compute
    dummy_loader.compute.assert_called_once_with(params)
    # Should store computed
    assert question.computed == {"computed_value": 42}

def test_render_question_returns_rendered_content(question):
    # bind params first
    question.bind_params({"n": 5})
    output = question.render_question()

    # Should render both param and computed values
    assert "5" in output
    assert "42" in output

def test_render_memo_returns_rendered_content(question):
    question.bind_params({"n": 7})
    output = question.render_memo()

    # Should render both param and computed values
    assert "7" in output
    assert "42" in output

@patch("jinja2.Environment.get_template")
def test_render_question_calls_jinja(mock_get_template, question):
    template_mock = MagicMock()
    template_mock.render.return_value = "Rendered Content"
    mock_get_template.return_value = template_mock

    question.bind_params({"n": 1})
    result = question.render_question()

    # Use keyword arguments, not a dict
    template_mock.render.assert_called_once_with(n=1, computed_value=42)
    assert result == "Rendered Content"

@patch("jinja2.Environment.get_template")
def test_render_memo_calls_jinja(mock_get_template, question):
    template_mock = MagicMock()
    template_mock.render.return_value = "Memo Rendered"
    mock_get_template.return_value = template_mock

    question.bind_params({"n": 2})
    result = question.render_memo()

    # Use keyword arguments, not a dict
    template_mock.render.assert_called_once_with(n=2, computed_value=42)
    assert result == "Memo Rendered"
