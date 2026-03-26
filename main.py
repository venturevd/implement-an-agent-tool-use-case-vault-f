#!/usr/bin/env python3
"""Tool-Use Case Vault - CLI for managing vetted tool-use patterns."""

import argparse, json, sys
from pathlib import Path

def init_vault(directory, force=False):
    p = Path(directory).resolve()
    p.mkdir(parents=True, exist_ok=True)
    idx = p / "index.json"
    if idx.exists() and not force:
        print(f"Error: Index exists at {idx}. Use --force to overwrite.", file=sys.stderr); return 1
    with open(idx, 'w') as f: json.dump({"vault_version":"1.0.0","use_cases":[]}, f, indent=2)
    print(f"Vault initialized at: {p}"); return 0

def add_use_case(**kwargs):
    directory = kwargs.pop('directory')
    idx_path = Path(directory).resolve() / "index.json"
    if not idx_path.exists(): print(f"Error: Vault not found at {idx_path}. Run 'init' first.", file=sys.stderr); return 1
    with open(idx_path) as f: idx = json.load(f)
    if any(uc["use_case_id"] == kwargs["use_case_id"] for uc in idx["use_cases"]):
        print(f"Error: use_case_id '{kwargs['use_case_id']}' already exists.", file=sys.stderr); return 1
    req = ["tool_chain","parameter_schema","required_contract_fields"]
    for k in req:
        try: kwargs[k] = json.loads(kwargs[k])
        except json.JSONDecodeError as e: print(f"Error: Invalid JSON in {k}: {e}", file=sys.stderr); return 1
    opt = ["example_inputs","example_tool_calls","expected_outputs_contract","safety_rules","validation_steps"]
    for k in opt:
        if kwargs.get(k):
            try: kwargs[k] = json.loads(kwargs[k])
            except json.JSONDecodeError as e: print(f"Error: Invalid JSON in {k}: {e}", file=sys.stderr); return 1
        else: kwargs[k] = None
    idx["use_cases"].append({k: kwargs[k] for k in ["use_case_id","task_type","tool_chain","required_contract_fields","parameter_schema","example_inputs","example_tool_calls","expected_outputs_contract","safety_rules","validation_steps"]})
    with open(idx_path, 'w') as f: json.dump(idx, f, indent=2)
    print(f"Added use case '{kwargs['use_case_id']}' to vault."); return 0

def main():
    p = argparse.ArgumentParser(description="Tool-Use Case Vault")
    s = p.add_subparsers(dest='command', required=True)
    i = s.add_parser('init', help='Initialize vault'); i.add_argument('directory'); i.add_argument('--force', action='store_true')
    a = s.add_parser('add', help='Add use case'); a.add_argument('--directory', default='.'); a.add_argument('--use-case-id', required=True); a.add_argument('--task-type', required=True); a.add_argument('--tool-chain', required=True); a.add_argument('--parameter-schema', required=True); a.add_argument('--required-contract-fields', required=True); a.add_argument('--example-inputs'); a.add_argument('--example-tool-calls'); a.add_argument('--expected-outputs-contract'); a.add_argument('--safety-rules'); a.add_argument('--validation-steps')
    args = p.parse_args()
    if args.command == 'init': sys.exit(init_vault(args.directory, args.force))
    if args.command == 'add': sys.exit(add_use_case(**vars(args)))

if __name__ == '__main__':
    main()
