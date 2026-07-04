"""UI tests for the Autocomplete Form using the Page Object.

Each test follows Arrange-Act-Assert and uses the shared `page` fixture
from `tests/ui/conftest.py` and the `AutocompletePage` page object.
"""

from __future__ import annotations

from typing import List

import pytest

from ..config.config import (
	BASE_URL,
	PAGE_PATH,
	VALID_INPUT_TEXT,
	INVALID_INPUT_TEXT,
	EXPECTED_SELECTED_SUGGESTION,
)
from ..pages.autocomplete_page import AutocompletePage


@pytest.mark.ui
def test_select_valid_suggestion(page) -> None:
	"""TC-01: Select a suggestion and submit successfully; verify success."""
	# Arrange
	autocomplete = AutocompletePage(page)
	autocomplete.open(BASE_URL, PAGE_PATH)  # using defaults from config

	# Act
	autocomplete.enter_text("agile")
	autocomplete.wait_for_page_load()
	autocomplete.select_suggestion(EXPECTED_SELECTED_SUGGESTION)
	assert autocomplete.get_input_value() == EXPECTED_SELECTED_SUGGESTION, "Selected suggestion should populate the input"
	autocomplete.click_next()

	# Assert
	assert autocomplete.is_success_displayed(), "Success message must be displayed after valid suggestion submission"


@pytest.mark.ui
def test_submit_valid_free_text(page) -> None:
	"""TC-02: Submit valid free-text and verify success."""
	# Arrange
	autocomplete = AutocompletePage(page)
	autocomplete.open(BASE_URL, PAGE_PATH)

	# Act
	autocomplete.enter_text(VALID_INPUT_TEXT)
	autocomplete.click_next()

	# Assert
	assert autocomplete.is_success_displayed(), "Success message must be displayed for valid free-text submission"


@pytest.mark.ui
def test_prefix_filtering(page) -> None:
	"""TC-03: Typing a prefix filters suggestions accordingly."""
	# Arrange
	autocomplete = AutocompletePage(page)
	autocomplete.open(BASE_URL, PAGE_PATH)

	# Act
	autocomplete.enter_text("agile meth")
	visible = autocomplete.get_visible_suggestions()

	# Assert
	assert visible, "There should be visible suggestions for the prefix 'agile meth'"
	assert all(s.lower().startswith("agile meth") for s in visible), "All visible suggestions must start with the typed prefix"


@pytest.mark.ui
def test_match_anywhere_filtering(page) -> None:
	"""TC-04: When match-anywhere mode is enabled, suggestions containing the term should be visible."""
	# Arrange
	autocomplete = AutocompletePage(page)
	autocomplete.open(BASE_URL, PAGE_PATH)

	# Act
	autocomplete.enter_text("method")
	visible = autocomplete.get_visible_suggestions()

	# Assert
	assert visible, "There should be visible suggestions when match-anywhere mode is enabled"
	assert any("method" in s.lower() for s in visible), "At least one visible suggestion must contain 'method'"


@pytest.mark.ui
def test_invalid_input_shows_error(page) -> None:
	"""TC-05: Submitting an invalid input shows an error message."""
	# Arrange
	autocomplete = AutocompletePage(page)
	autocomplete.open(BASE_URL, PAGE_PATH)

	# Act
	autocomplete.enter_text(INVALID_INPUT_TEXT)
	autocomplete.click_next()

	# Assert
	assert autocomplete.is_error_displayed(), "Error message must be displayed for invalid input submission"


@pytest.mark.ui
def test_no_matching_suggestions(page) -> None:
	"""TC-06: Typing a non-matching prefix hides all suggestions."""
	# Arrange
	autocomplete = AutocompletePage(page)
	autocomplete.open(BASE_URL, PAGE_PATH)

	# Act
	autocomplete.enter_text("xyz")
	visible = autocomplete.get_visible_suggestions()

	# Assert
	assert len(visible) == 0, "No suggestions should be visible for a non-matching prefix"

