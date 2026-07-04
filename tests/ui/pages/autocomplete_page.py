"""Page Object for the Autocomplete Form page."""

from playwright.sync_api import Locator, Page


class AutocompletePage:
    """Page Object for the Autocomplete Form."""

    def __init__(self, page: Page) -> None:
        self.page = page
        self.input_field: Locator = page.locator("#input-field")
        self.suggestion_list: Locator = page.locator(".suggestions")
        self.suggestion_items: Locator = self.suggestion_list.locator("li")
        self.next_button: Locator = page.locator("#next-button")
        self.error_message: Locator = page.locator(".error-message")
        self.success_message: Locator = page.locator(".success-container")

    def open(self, base_url: str, page_path: str) -> None:
        """Navigate to the autocomplete page."""
        normalized_base = base_url.rstrip("/")
        normalized_path = page_path if page_path.startswith("/") else f"/{page_path}"
        self.page.goto(f"{normalized_base}{normalized_path}")

    def enter_text(self, text: str) -> None:
        """Enter text into the autocomplete input field."""
        self.input_field.fill(text)

    def clear_input(self) -> None:
        """Clear the autocomplete input field."""
        self.input_field.fill("")

    def get_input_value(self) -> str:
        """Return the current value of the input field."""
        return self.input_field.input_value()

    def get_all_suggestions(self) -> list[str]:
        """Return the text of all suggestion items."""
        return [item.inner_text().strip() for item in self.suggestion_items.all()]

    def get_visible_suggestions(self) -> list[str]:
        """Return the text of suggestions currently visible to the user."""
        visible_suggestions: list[str] = []
        for index in range(self.suggestion_items.count()):
            suggestion = self.suggestion_items.nth(index)
            if suggestion.is_visible():
                visible_suggestions.append(suggestion.inner_text().strip())
        return visible_suggestions

    def select_suggestion(self, suggestion_text: str) -> None:
        """Select a suggestion item by visible text."""
        self.suggestion_items.filter(has_text=suggestion_text).first.click()

    def click_next(self) -> None:
        """Click the Next button to submit the form."""
        self.next_button.click()

    def get_error_message(self) -> str:
        """Return the current error message text."""
        return self.error_message.inner_text().strip()

    def get_success_message(self) -> str:
        """Return the current success message text."""
        return self.success_message.inner_text().strip()

    def is_error_displayed(self) -> bool:
        """Return true if the error message element is visible."""
        return self.error_message.is_visible()

    def is_success_displayed(self) -> bool:
        """Return true if the success message element is visible."""
        return self.success_message.is_visible()

    def wait_for_page_load(self) -> None:
        """Wait for the autocomplete page to be ready for interaction."""
        self.input_field.wait_for(state="visible")
        self.next_button.wait_for(state="visible")
        self.suggestion_list.wait_for(state="attached")

