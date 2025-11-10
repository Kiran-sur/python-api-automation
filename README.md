# Jira API Test Automation Framework

This project is a test automation framework for the Jira API, built using Python and the Behave BDD (Behavior-Driven Development) library. It demonstrates how to structure API tests, manage configuration, and automate common Jira operations.

## Features

The framework currently includes test scenarios for the following Jira API endpoints:

- **Get Projects**: Fetches a list of all accessible projects.
- **Create Issue**: Creates a new issue (e.g., Task, Story) in a specified project.
- **Delete Issue**: Deletes an existing issue using its ID.

## Project Structure

The project is organized to promote reusability and maintainability:

```
├── feature/
│   ├── jiraApi.feature       # Gherkin feature file with test scenarios
│   └── steps/
│       └── steps.py          # Python step definitions for the scenarios
├── utilities/
│   ├── configuration.py      # Handles loading config from properties.ini
│   ├── payload.py            # Generates JSON payloads for API requests
│   ├── requestDetails.py     # Constructs API request components (URL, auth, headers)
│   ├── shared_data.py        # Shares state (e.g., created issue ID) between scenarios
│   └── properties.ini        # Configuration file for credentials and domain
├── allure_result_folder/     # Stores Allure report data
└── README.md                 # This file
```

## Setup and Installation

Follow these steps to get the project up and running on your local machine.

### Prerequisites

- Python 3.8+
- A Jira Cloud instance with API access
- create  API key for the same

### Steps

1.  **Clone the repository** (or use your local copy):
    ```bash
    git clone <your-repository-url>
    cd python-api-automation
    ```

2.  **Create and activate a virtual environment** (recommended):
    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies**:
    Create a `requirements.txt` file with the following content and then run the install command.
    ```
    behave
    requests
    allure-behave
    ```
    Now, install the packages:
    ```bash
    pip install -r requirements.txt
    ```

## Configuration

Before running the tests, you must update the `utilities/properties.ini` file with your Jira domain, email, and API token.

```ini
[JIRA]
JIRA_DOMAIN = https://your-domain.atlassian.net
EMAIL = your-email@example.com
API_TOKEN = YourJiraAPIToken
```

## Running the Tests

To execute the tests and generate a report with Allure, run the following command from the project's root directory:

```bash
behave -f allure_behave.formatter:AllureFormatter -o allure_result_folder ./feature
```

### Viewing the Allure Report

After the tests have finished, you can generate and view the HTML report:

```bash
allure serve allure_result_folder
```

This will start a local web server and open the report in your default browser.