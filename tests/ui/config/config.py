"""UI test configuration values for the autocomplete form framework."""

# Application configuration
BASE_URL = "https://test.com"
PAGE_PATH = "/autocomplete-form"
DEFAULT_BROWSER = "chromium"
HEADLESS = True
DEFAULT_TIMEOUT_SECONDS = 30
SLOW_MO_MILLISECONDS = 0

# Test data
VALID_INPUT_TEXT = "agile methodology"
INVALID_INPUT_TEXT = "invalid option"
EXPECTED_SELECTED_SUGGESTION = "agile methodology"
EXPECTED_SUCCESS_MESSAGE = "Success! Your response has been recorded."
EXPECTED_ERROR_MESSAGE = "Error: Invalid input. Please select a valid suggestion."

# Browser configuration
BROWSER_NAME = "chromium"
VIEWPORT_WIDTH = 1280
VIEWPORT_HEIGHT = 720

# Framework behavior
SCREENSHOT_ON_FAILURE = True
RETRY_COUNT = 1
DEFAULT_WAIT_TIMEOUT_SECONDS = 10

# Environment configuration
ENVIRONMENT_NAME = "QA"
DEBUG_MODE = False

