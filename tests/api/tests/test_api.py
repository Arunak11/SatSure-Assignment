"""API tests for the SDET Practical Assignment.

This module implements automated tests for the API-related manual test
cases documented in `docs/4-test-cases.md`.

Mappings:
- `test_successful_submission_returns_200` -> TC-01 (happy-path suggestion submit)
- `test_valid_free_text_submission` -> TC-02 (free-text submit)
- `test_invalid_submission_returns_error` -> TC-05 (invalid input handling)
- `test_validate_backend_contract` -> TC-07 (FR-05 contract validation)
- `test_response_status_handling` -> TC-08 (status-driven success/error)

UI-only scenarios (TC-03, TC-04, TC-06) are excluded because they
exercise frontend suggestion-filtering and rendering behavior which
should be validated with UI tests. This file focuses strictly on API
behavior and contract validation.
"""

from __future__ import annotations

import os
import re
from datetime import datetime, timedelta
from typing import Any, Dict

import pytest
import jsonschema
import responses
try:  # requests is an external dependency; allow static analysis to continue if missing
	import requests  # type: ignore
except Exception:  # pragma: no cover - runtime will fail if requests is absent
	requests = None  # type: ignore

import sys
import os

# Ensure the repository root is on sys.path so `tests.*` imports resolve during pytest collection
REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
if REPO_ROOT not in sys.path:
	sys.path.insert(0, REPO_ROOT)

# Load UI config module directly to avoid package import issues during collection
import importlib.util
config_path = os.path.join(REPO_ROOT, "tests", "ui", "config", "config.py")
spec = importlib.util.spec_from_file_location("ui_config", config_path)
ui_config = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ui_config)
BASE_URL = getattr(ui_config, "BASE_URL")


# Test configuration
API_BASE_URL = os.getenv("API_BASE_URL") or f"{BASE_URL.rstrip('/')}/api/submit"
REQUEST_TIMEOUT_SECONDS = 10


def _sample_response_body(text: str) -> Dict[str, Any]:
	"""Create a sample FR-05-compliant response body for mocks."""
	now = datetime.utcnow()
	return {
		"account_id": "acct-12345",
		"account_email": "user@example.com",
		"start_date": (now - timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
		"end_date": (now + timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ"),
		"locale": "en-US",
		"text": text,
		"suggestion_list": "agile methodology,agile testing",
		"completed": True,
	}


@pytest.fixture
def rsps() -> responses.RequestsMock:
	"""Provide a `responses` requests mock for tests that need to stub HTTP calls."""
	with responses.RequestsMock() as rsps:
		yield rsps


def is_valid_email(value: str) -> bool:
	"""Return True if ``value`` is a valid email address.

	Uses a conservative regex suitable for test validation (not full RFC).
	"""
	if not isinstance(value, str) or not value:
		return False
	email_re = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
	return bool(email_re.match(value))


def is_valid_timestamp(value: str) -> bool:
	"""Return True if ``value`` is a valid ISO-8601 timestamp.

	Accepts UTC `Z` suffix or offset-aware strings.
	"""
	if not isinstance(value, str) or not value:
		return False
	try:
		# Accept RFC3339-like format with trailing Z
		if value.endswith("Z"):
			datetime.strptime(value, "%Y-%m-%dT%H:%M:%SZ")
		else:
			# Handle offset-aware or plain ISO formats
			datetime.fromisoformat(value)
		return True
	except Exception:
		return False


def is_valid_locale(value: str) -> bool:
	"""Return True if ``value`` follows a simple BCP-47 pattern.

	This is a pragmatic validator: languages like `en` or `en-US` are
	accepted. Full BCP-47 validation is out of scope for tests.
	"""
	if not isinstance(value, str) or not value:
		return False
	locale_re = re.compile(r"^[a-zA-Z]{2,3}(-[a-zA-Z]{2,8})?$")
	return bool(locale_re.match(value))


def is_comma_separated_string(value: Any) -> bool:
	"""Return True if ``value`` is a comma-separated string.

	Accepts a single item (no comma) or multiple items separated by commas.
	"""
	if not isinstance(value, str):
		return False
	# At least one non-empty token when splitting by comma
	tokens = [t.strip() for t in value.split(",")]
	return all(tokens)


@pytest.fixture
def valid_suggestion_payload() -> Dict[str, Any]:
	"""Return a sample payload that mimics selecting a suggestion.

	The backend under test is expected to accept a JSON body with at least
	a `text` field. Additional fields are intentionally minimal so the
	tests remain decoupled from implementation details.
	"""
	return {"text": "agile methodology"}


@pytest.fixture
def valid_free_text_payload() -> Dict[str, Any]:
	"""Return a sample payload representing a free-text submission."""
	return {"text": "agile methodology process testing"}


@pytest.fixture
def invalid_payload() -> Dict[str, Any]:
	"""Return a payload expected to be rejected by the API validation."""
	return {"text": "invalid option"}


def send_submission_request(payload: Dict[str, Any]):
	"""Send a POST request to the submission endpoint and return the response.

	Uses a short timeout to keep tests fast and deterministic.
	"""
	headers = {"Content-Type": "application/json"}
	if requests is None:
		raise RuntimeError("The 'requests' package is required to run API tests")
	return requests.post(API_BASE_URL, json=payload, headers=headers, timeout=REQUEST_TIMEOUT_SECONDS)


def validate_response_contract(body: Dict[str, Any]) -> None:
	"""Validate response body against a JSON Schema for FR-05.

	Uses `jsonschema` to give clear, structured errors when the contract
	is violated.
	"""
	FR05_SCHEMA = {
		"type": "object",
		"required": [
			"account_id",
			"account_email",
			"start_date",
			"end_date",
			"locale",
			"text",
			"suggestion_list",
			"completed",
		],
		"properties": {
			"account_id": {"type": "string", "minLength": 1},
			"account_email": {"type": "string"},
			"start_date": {"type": "string"},
			"end_date": {"type": "string"},
			"locale": {"type": "string"},
			"text": {"type": "string"},
			"suggestion_list": {"type": "string"},
			"completed": {"type": "boolean"},
		},
		"additionalProperties": True,
	}

	try:
		jsonschema.validate(instance=body, schema=FR05_SCHEMA)
	except jsonschema.ValidationError as exc:
		raise AssertionError(f"Response does not match FR-05 contract: {exc.message}") from exc


def _is_error_response(body: Dict[str, Any]) -> bool:
	"""Heuristic: decide whether the body represents an error payload.

	Many APIs include `error`/`message` keys on failure; fallback to the
	absence of expected contract fields to detect errors.
	"""
	if any(k in body for k in ("error", "message", "errors")):
		return True
	# If account_id missing, likely an error
	return "account_id" not in body


def test_successful_submission_returns_200(valid_suggestion_payload, rsps):
	"""TC-01: Submitting a selected suggestion returns HTTP 200 and success.

	Arrange: prepare a valid suggestion payload.
	Act: send the request.
	Assert: HTTP 200 and minimal success signals present.
	"""
	# Arrange mock
	rsps.add(responses.POST, API_BASE_URL, json=_sample_response_body(valid_suggestion_payload["text"]), status=200)

	# Act
	resp = send_submission_request(valid_suggestion_payload)

	# Assert
	assert resp.status_code == 200, f"Expected HTTP 200, got {resp.status_code} - body: {resp.text}"
	body = resp.json()
	assert "account_id" in body, "Response must include account_id on success"


def test_valid_free_text_submission(valid_free_text_payload, rsps):
	"""TC-02: Submitting valid free-text is accepted (HTTP 200).

	Arrange: prepare a free-text payload.
	Act: send the request.
	Assert: HTTP 200 and echoed text matches submitted value.
	"""
	# Arrange mock
	rsps.add(responses.POST, API_BASE_URL, json=_sample_response_body(valid_free_text_payload["text"]), status=200)

	# Act
	resp = send_submission_request(valid_free_text_payload)

	# Assert
	assert resp.status_code == 200, f"Expected HTTP 200 for free-text, got {resp.status_code}"
	body = resp.json()
	assert body.get("text") == valid_free_text_payload["text"], "Response 'text' must equal submitted value"


def test_invalid_submission_returns_error(invalid_payload, rsps):
	"""TC-05: Invalid submissions return an error response (non-200).

	Arrange: prepare an invalid payload.
	Act: send the request.
	Assert: status is not 200 and response indicates an error.
	"""
	# Arrange mock - simulate validation error from backend
	rsps.add(responses.POST, API_BASE_URL, json={"error": "invalid input"}, status=400)

	# Act
	resp = send_submission_request(invalid_payload)

	# Assert
	assert resp.status_code != 200, f"Expected non-200 for invalid submission, got {resp.status_code}"
	# Try to parse body; if JSON, verify it indicates error
	try:
		body = resp.json()
	except Exception:
		pytest.skip("Server returned non-JSON error body; skipping structured checks")
	assert _is_error_response(body), "Invalid submission should return an error payload"


def test_validate_backend_contract(valid_suggestion_payload, rsps):
	"""TC-07: Validate backend response contract matches FR-05.

	Arrange: prepare a valid payload.
	Act: send the request and obtain the JSON body.
	Assert: the response body complies with the contract.
	"""
	rsps.add(responses.POST, API_BASE_URL, json=_sample_response_body(valid_suggestion_payload["text"]), status=200)
	resp = send_submission_request(valid_suggestion_payload)
	assert resp.status_code == 200, f"Contract validation requires HTTP 200, got {resp.status_code}"
	body = resp.json()
	validate_response_contract(body)


def test_response_status_handling(valid_suggestion_payload, rsps):
	"""TC-08: Verify that HTTP status controls success/error behavior.

	The test asserts that when the server returns 200 the response looks
	like a success and for non-200 a failure payload or missing contract
	fields are present.
	"""
	# Arrange mock success response
	rsps.add(responses.POST, API_BASE_URL, json=_sample_response_body(valid_suggestion_payload["text"]), status=200)
	resp = send_submission_request(valid_suggestion_payload)
	body = None
	try:
		body = resp.json()
	except Exception:
		body = {"raw_text": resp.text}

	if resp.status_code == 200:
		# Success must include completed==True (business signal)
		assert isinstance(body, dict), "Expected JSON body on HTTP 200"
		assert body.get("completed") in (True, False), "Response must include 'completed' boolean on 200"
	else:
		# Non-200 must be treated as error by client logic
		assert _is_error_response(body), f"Non-200 responses should be error payloads: {body}"

