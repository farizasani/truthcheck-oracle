# TruthCheck Oracle — GenLayer intelligent contract

An oracle that resolves conflicting claims: anyone submits two opposing
claims plus short evidence, and GenLayer validators (LLM consensus) decide
which claim is more likely true. The verdict and its reasoning are stored
on-chain.

Built for submission as a **contribution type 41** (project) on
GenLayer Portal. The contract follows the official
[genlayer-project-boilerplate](https://github.com/genlayerlabs/genlayer-project-boilerplate)
patterns: `gl.Contract`, `TreeMap`/`u256` storage, `gl.nondet.exec_prompt`
inside `gl.eq_principle.strict_eq`.

## Files

| File | What it is |
|---|---|
| `contracts/truthcheck_oracle.py` | The intelligent contract (one file, ~150 lines) |
| `README.md` | This file |
| `submission-portal-type41.md` | Copy-paste texts for the Portal form |
| `requirements.txt` | Python deps for linting / direct tests |

## Contract API

| Method | Type | What it does |
|---|---|---|
| `submit_dispute(claim_a, claim_b, evidence, source_url)` | write | Opens a dispute, returns its id (`dispute_0`, `dispute_1`, …) |
| `resolve_dispute(dispute_id)` | write | Validators judge it; returns `{"winner": 0/1/-1, "reasoning": "..."}` |
| `get_dispute(dispute_id)` | view | Reads one dispute (resolved or not) |
| `get_dispute_count()` | view | How many disputes exist |
| `get_resolved_count(address)` | view | How many disputes an address has resolved |

Winner codes: `0` = Claim A is more likely true, `1` = Claim B,
`-1` = the evidence cannot decide.

## Example

```
submit_dispute(
  claim_a="The Eiffel Tower is in Paris.",
  claim_b="The Eiffel Tower is in London.",
  evidence="The Eiffel Tower is a famous landmark in Paris, France.",
  source_url="https://en.wikipedia.org/wiki/Eiffel_Tower"
)
// -> "dispute_0"

resolve_dispute("dispute_0")
// -> {"winner": 0, "reasoning": "The evidence and common knowledge place the Eiffel Tower in Paris, not London."}
```

## Install & check (local, no wallet needed)

```shell
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Lint the contract (catches forbidden imports, bad storage types, ...)
genvm-lint check contracts/truthcheck_oracle.py
```

## Deploy in GenLayer Studio (Fariza does this himself)

1. Open [GenLayer Studio](https://studio.genlayer.com/) and connect a
   wallet (MetaMask). Get test GEN from the faucet / the "Get test GEN"
   button — test tokens only, never real money.
2. Create a new contract, paste the contents of
   `contracts/truthcheck_oracle.py`, and deploy it.
3. Copy the deployed contract address from
   `https://explorer-studio.genlayer.com/address/<address>` — this is the
   "Contract link" for the Portal form.

## Use it after deploy

1. Call `submit_dispute` with two conflicting claims + evidence.
2. Call `resolve_dispute` with the returned dispute id and wait for
   consensus (a minute or two).
3. Call `get_dispute` to read the winner and the reasoning.

## Notes

- Testnet only. No real funds, no mainnet.
- The judge is an LLM run by validators; verdicts reflect the evidence
  given, so short, factual evidence gives the clearest results.
- License: MIT.
