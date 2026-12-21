from pydantic import ValidationError
import pytest
from app.core.ollama.config import OllamaSettings


@pytest.fixture()
def test_settings():
    return {
        "model_name": "my_model",
        "base_url": "http://localhost:11434",
        "timeout": 10
    }


def test_valid_ollama_settings(test_settings):
    ollama_settings = OllamaSettings(**test_settings)

    assert ollama_settings.model_name == "my_model"
    assert str(ollama_settings.base_url).rstrip("/") == "http://localhost:11434"
    assert ollama_settings.timeout == 10


def test_negative_timeout_is_rejected(test_settings):
    test_settings["timeout"] = -5

    with pytest.raises(ValidationError) as validation_error:
        OllamaSettings(**test_settings)

    error = validation_error.value.errors()[0]
    assert error["loc"] == ("timeout",)     # Verify that the validation error belongs to the timeout field
    assert error["type"] == "greater_than"  # and that it violates the greater-than-zero constraint.


def test_default_timeout(test_settings):
    del test_settings["timeout"]

    ollama_settings = OllamaSettings(**test_settings)

    assert ollama_settings.timeout == 60.0


def test_invalid_url_is_rejected(test_settings):
    test_settings["base_url"] = "random test here"

    with pytest.raises(ValidationError) as validation_error:
        OllamaSettings(**test_settings)

    error = validation_error.value.errors()[0]
    assert error["loc"] == ("base_url",)    # Verify that the validation error belongs to the base_url field
    assert error["type"] == "url_parsing"   # and that it violates the parsing constraint.


def test_required_model_name(test_settings):
    del test_settings["model_name"]

    with pytest.raises(ValidationError) as validation_error:
        OllamaSettings(**test_settings)

    error = validation_error.value.errors()[0]
    assert error["loc"] == ("model_name",)  # Verify that the validation error belongs to the model_name field
    assert error["type"] == "missing"       # and that it violates the required (missing) constraint.
