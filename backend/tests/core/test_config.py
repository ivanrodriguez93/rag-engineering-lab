from app.core.config import Settings

def test_load_settings_from_env(monkeypatch):
    with monkeypatch.context() as m:
        m.setenv("OLLAMA__MODEL_NAME", "model_name_test")
        m.setenv("OLLAMA__BASE_URL", "http://localhost:11434")
        m.setenv("OLLAMA__TIMEOUT", "30")

        settings = Settings(_env_file=None)

        assert settings.ollama.model_name == "model_name_test"
        assert str(settings.ollama.base_url).rstrip("/") == "http://localhost:11434"
        assert settings.ollama.timeout == 30