# Step 3: Create Vault Addition Script

**File to create:** `main.py`
**Estimated size:** ~200 lines

## Instructions

Write a Python script that implements the `vault add` command. This script should ingest a use case described by the following fields: `use_case_id`, `task_type`, `tool_chain` (ordered tool names), `required_contract_fields`, and `parameter_schema` (JSON schema). The script should append this use case to the index file created by the `vault init` script. The script should accept these fields as command-line arguments and validate them before adding to the index file. BUDGET: ≤50 LOC, 1 file only.

## Verification

Run: `python3 main.py --help`
