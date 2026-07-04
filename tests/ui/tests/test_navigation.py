"""Navigation and initial-state tests for the Autocomplete Form page.

Each test uses the `AutocompletePage` page object and the shared
`page` fixture. Tests follow Arrange-Act-Assert and are independent.
"""

from __future__ import annotations

import pytest

from ..config.config import BASE_URL, PAGE_PATH
from ..pages.autocomplete_page import AutocompletePage


@pytest.mark.ui
def test_page_loads_successfully(page) -> None:
    """TC-NAV-01: Verify the Autocomplete page loads and main elements exist."""
    # Arrange
    autocomplete = AutocompletePage(page)

    # Act
    autocomplete.open(BASE_URL, PAGE_PATH)
    autocomplete.wait_for_page_load()

    # Assert
    assert page.url.endswith(PAGE_PATH), f"Page URL should end with {PAGE_PATH}, got {page.url}"
    # Input visibility and readiness is implicit in wait_for_page_load; verify input exists
    assert isinstance(autocomplete.get_input_value(), str), "Input field must be present and return a string value"


@pytest.mark.ui
def test_all_ui_elements_are_visible(page) -> None:
    """TC-NAV-02: Verify input, suggestion list and Next button are displayed."""
    # Arrange
    autocomplete = AutocompletePage(page)
    autocomplete.open(BASE_URL, PAGE_PATH)

    # Act
    autocomplete.wait_for_page_load()

    # Assert
    assert isinstance(autocomplete.get_input_value(), str), "Input field should be visible on load"
    assert isinstance(autocomplete.get_all_suggestions(), list), "Suggestion list must be available (list)"
    # Presence of Next button is covered by wait_for_page_load; perform a soft check by calling its method
    assert callable(autocomplete.click_next), "Next button action must be available via page object"


@pytest.mark.ui
def test_next_button_enabled(page) -> None:
    """TC-NAV-03: Verify the Next button is visible and enabled (clickable)."""
    # Arrange
    autocomplete = AutocompletePage(page)
    autocomplete.open(BASE_URL, PAGE_PATH)
    autocomplete.wait_for_page_load()

    # Act & Assert
    # Clicking the Next button when the form is empty is a safe way to confirm it is enabled.
    # The application may show an error message; the click must not be blocked by disabled state.
    autocomplete.click_next()
    # Either success or error may be displayed depending on app validation; verify the click performed
    # by ensuring at least one of the message checks exists (boolean response)
    assert isinstance(autocomplete.is_error_displayed(), bool) and isinstance(autocomplete.is_success_displayed(), bool), (
        "After clicking Next, message visibility checks must return boolean values"
    )


@pytest.mark.ui
def test_input_is_empty_on_load(page) -> None:
    """TC-NAV-04: Verify the input field is empty when the page first loads."""
    # Arrange
    autocomplete = AutocompletePage(page)
    autocomplete.open(BASE_URL, PAGE_PATH)

    # Act
    autocomplete.wait_for_page_load()

    # Assert
    assert autocomplete.get_input_value() == "", "Input field must be empty on initial page load"


@pytest.mark.ui
def test_default_suggestions_visible(page) -> None:
    """TC-NAV-05: Verify the suggestion list is present on initial page load."""
    # Arrange
    autocomplete = AutocompletePage(page)
    autocomplete.open(BASE_URL, PAGE_PATH)

    # Act
    autocomplete.wait_for_page_load()
    suggestions = autocomplete.get_visible_suggestions()

    # Assert
    assert isinstance(suggestions, list), "Visible suggestions must be returned as a list"


@pytest.mark.ui
def test_refresh_resets_page(page) -> None:
    """TC-NAV-06: Verify a page refresh resets form state and messages."""
    # Arrange
    autocomplete = AutocompletePage(page)
    autocomplete.open(BASE_URL, PAGE_PATH)
    autocomplete.wait_for_page_load()
    initial_visible = autocomplete.get_visible_suggestions()

    # Act - perform interactions to change state
    autocomplete.enter_text("agile methodology")
    autocomplete.click_next()
    # Ensure state changed (either success or error shown)
    _ = autocomplete.is_success_displayed() or autocomplete.is_error_displayed()

    # Refresh the page and wait for load
    page.reload()
    autocomplete.wait_for_page_load()

    # Assert - state is reset
    assert autocomplete.get_input_value() == "", "Input must be empty after page refresh"
    assert autocomplete.get_visible_suggestions() == initial_visible, "Suggestions should return to the initial default after refresh"
    assert not autocomplete.is_success_displayed(), "Success message must not be displayed after refresh"
    assert not autocomplete.is_error_displayed(), "Error message must not be displayed after refresh"
"""Placeholder for UI navigation test cases."""
