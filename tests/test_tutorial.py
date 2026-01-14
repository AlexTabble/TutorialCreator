import os
import pytest
from unittest.mock import patch, mock_open

from tutorialcreator.tutorial import Tutorial
from tutorialcreator.question import Question
from tutorialcreator.tutorialconfig import TutorialConfig

# ----------------------------
# Fixtures
# ----------------------------

@pytest.fixture
def dummy_config():
    class DummyConfig:
        def get_question_params(self, question_id):
            return {"param1": 1, "param2": 2}

        def get_tutorial_params(self):
            return {"title": "Test Tutorial", "author": "Tester"}

    return DummyConfig()

@pytest.fixture
def dummy_question():
    class DummyQuestion:
        id = "Q1"

        def bind_params(self, params):
            self.params = params

        def render_question(self):
            return f"Question content with params: {self.params}"

        def render_memo(self):
            return f"Memo content with params: {self.params}"

    return DummyQuestion()

@pytest.fixture
def tutorial(dummy_config):
    return Tutorial(name="Tutorial1", output_dir="/tmp", config=dummy_config)

# ----------------------------
# Tests
# ----------------------------

def test_add_question(tutorial, dummy_question):
    tutorial.add_question(dummy_question)
    assert len(tutorial.Questions) == 1
    assert tutorial.Questions[0] == dummy_question

def test_create_document_content(tutorial, dummy_question):
    tutorial.add_question(dummy_question)
    # access private method for testing
    tutorial._Tutorial__create_document_content()

    # The tutorial and memo should contain rendered content
    assert "Question content with params" in tutorial.tutorial
    assert "Memo content with params" in tutorial.memo
    assert "\n---\n" in tutorial.tutorial
    assert "\n---\n" in tutorial.memo

def test_yaml_header(tutorial):
    header = tutorial._Tutorial__create_yaml_header()
    # Should contain the YAML front matter
    assert header.startswith("---")
    assert "title: Test Tutorial" in header
    assert "author: Tester" in header
    assert header.endswith("---\n")

def test_bind_document(tutorial, dummy_question):
    tutorial.add_question(dummy_question)
    doc_content = tutorial.bind_document()
    memo_content = tutorial.bind_document(is_memo=True)

    # Should contain tutorial or memo content
    assert "Question content with params" in doc_content
    assert "Memo content with params" in memo_content

@patch("builtins.open", new_callable=mock_open)
def test_create_quarto(mock_file, tutorial, dummy_question):
    tutorial.add_question(dummy_question)
    tutorial.create_quarto()

    # Check that the files are attempted to be opened for writing
    mock_file.assert_any_call(tutorial.tut_path, "w")
    mock_file.assert_any_call(tutorial.memo_path, "w")

    # Check that write was called
    handle = mock_file()
    assert handle.write.call_count == 2

@patch("subprocess.run")
def test_render_calls_quarto(mock_run, tutorial, dummy_question):
    tutorial.add_question(dummy_question)
    tutorial.render(is_preview=False)

    # Quarto render should be called twice (tutorial + memo)
    assert mock_run.call_count == 2
    # Check first call contains tutorial path
    assert tutorial.tut_path in str(mock_run.call_args_list[0])
    assert tutorial.memo_path in str(mock_run.call_args_list[1])
