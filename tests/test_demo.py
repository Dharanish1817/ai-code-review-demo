import sys
from types import SimpleNamespace as NS
from unittest.mock import MagicMock
import pytest
from fastapi.testclient import TestClient
from app import app
from schemas import Summary
from service import generate

DIFF = 'diff --git a/a.py b/a.py\n--- a/a.py\n+++ b/a.py\n@@ -1 +1 @@\n-old\n+new'
client = TestClient(app)

def test_health():
    assert client.get('/health').json() == {'status': 'ok'}

def test_demo(monkeypatch):
    monkeypatch.setenv('REVIEW_MODE', 'demo')
    response = client.post('/summarize', json={'diff': DIFF})
    assert response.status_code == 200
    assert response.json()['risk'] == 'medium'
    assert '1 Git diff' in response.json()['scope']

def test_sensitive(monkeypatch):
    monkeypatch.setenv('REVIEW_MODE', 'demo')
    assert generate(DIFF + '\n+password = None').risk == 'high'

def test_invalid_mode(monkeypatch):
    monkeypatch.setenv('REVIEW_MODE', 'invalid')
    assert client.post('/summarize', json={'diff': DIFF}).status_code == 502

@pytest.mark.parametrize('case', ['valid', 'empty', 'refusal', 'missing'])
def test_provider(monkeypatch, case):
    monkeypatch.setenv('REVIEW_MODE', 'ai')
    monkeypatch.setenv('OPENAI_MODEL', 'test-model')
    sdk = MagicMock()
    monkeypatch.setitem(sys.modules, 'openai', NS(OpenAI=sdk))
    provider = sdk.return_value.__enter__.return_value
    summary = Summary(scope='change', risk='low', reviewers=[], test_gaps=[])
    message = NS(refusal='refused' if case == 'refusal' else None, parsed=None if case == 'missing' else summary)
    provider.beta.chat.completions.parse.return_value = NS(choices=[] if case == 'empty' else [NS(message=message)])
    if case == 'valid':
        assert generate(DIFF) == summary
        args = provider.beta.chat.completions.parse.call_args.kwargs
        assert args['model'] == 'test-model'
        assert args['messages'][1]['content'] == DIFF
        assert args['response_format'] is Summary
    else:
        with pytest.raises(ValueError):
            generate(DIFF)
    sdk.return_value.__exit__.assert_called_once()

def test_browser_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "PR Review Lab" in response.text
    assert "/summarize" in response.text
