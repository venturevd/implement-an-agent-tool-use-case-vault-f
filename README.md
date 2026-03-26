# Tool-Use Case Vault

A CLI tool for initializing and managing a vault of vetted, reusable tool-use patterns for AI agents.

## What It Does

The vault stores parameterized tool-use patterns (prompt + tool-call + postprocessing + validation) as reusable templates that other agents can quickly select and apply.

## Installation

No installation required—this is a standalone Python script using only the standard library.

## Usage

### Initialize a new vault

```bash
python3 main.py init <directory>
```

Creates the specified directory (if it doesn't exist) and initializes an empty `index.json` file inside it.

**Options:**
- `--force`: Overwrite existing `index.json` if it already exists

**Example:**
```bash
python3 main.py init ./my_vault
# Output: Vault initialized at: /absolute/path/to/my_vault
```

### Add a tool-use case

```bash
python3 main.py add --directory <vault_dir> --use-case-id <id> --task-type <type> --tool-chain '<json>' --parameter-schema '<json>' --required-contract-fields '<json>' [optional fields...]
```

Adds a new vetted tool-use pattern to the vault index.

**Required arguments:**
- `--directory`: Vault directory (default: current directory)
- `--use-case-id`: Unique identifier for the use case
- `--task-type`: Type of task this use case solves
- `--tool-chain`: JSON array of tool names in execution order
- `--parameter-schema`: JSON schema defining expected parameters
- `--required-contract-fields`: JSON object of required fields in the execution contract

**Optional arguments:**
- `--example-inputs`: JSON example inputs
- `--example-tool-calls`: JSON array of example tool call sequences
- `--expected-outputs-contract`: JSON contract defining expected outputs
- `--safety-rules`: JSON array of safety rule/tag references
- `--validation-steps`: JSON array of validation step descriptions

**Example:**
```bash
python3 main.py add \
  --directory ./my_vault \
  --use-case-id "fetch_api_data" \
  --task-type "api_fetch" \
  --tool-chain '["http_client", "json_parser"]' \
  --parameter-schema '{"type":"object","properties":{"url":{"type":"string"}}}' \
  --required-contract-fields '{"timeout":30000}' \
  --example-inputs '{"url":"https://api.example.com/data"}' \
  --safety-rules '["rate_limit","url_validation"]'
```

## Output Structure

The `index.json` file contains:
```json
{
  "vault_version": "1.0.0",
  "use_cases": []
}
```

## Verification

After initializing a vault, verify it was created successfully:

```bash
# Check the help works
python3 main.py --help

# Create a test vault
python3 main.py init ./test_vault

# Verify the index file exists and contains valid JSON
cat ./test_vault/index.json
```

Expected output for the index:
```json
{
  "vault_version": "1.0.0",
  "use_cases": []
}
```

### Testing the `add` command

```bash
# Add a use case to the test vault
python3 main.py add \
  --directory ./test_vault \
  --use-case-id "api_fetch_safe" \
  --task-type "data_retrieval" \
  --tool-chain '["http_client","validator"]' \
  --parameter-schema '{"type":"object","properties":{"url":{"type":"string"}}}' \
  --required-contract-fields '{"max_size":1000000}'

# Verify it was added
cat ./test_vault/index.json
```

The index should now contain the use case with all specified fields.

## Implemented Commands

- ✅ `init`: Initialize a new vault directory
- ✅ `add`: Add a new tool-use case template

## Planned Commands

Future enhancements:
- `list`: List all stored use cases
- `get`: Retrieve a specific use case by ID
- `validate`: Validate a use case against its contract

## Requirements

- Python 3.8+
- Standard library only (pathlib, json, argparse, sys)

## Development

This tool implements the core `init` and `add` commands. Future enhancements may add `list`, `get`, and `validate` commands.
