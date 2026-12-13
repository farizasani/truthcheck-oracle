# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
"""
TruthCheck Oracle — an intelligent contract that resolves conflicting claims.

How it works
------------
1. Anyone submits a dispute: two conflicting claims (A vs B) plus a short
   piece of evidence and an optional source URL.
2. Anyone calls resolve_dispute(). GenLayer validators run an LLM judge over
   the two claims and the evidence, and consensus (equivalence principle)
   decides which claim is more likely true.
3. The verdict — winner + one or two sentences of reasoning — is stored
   on-chain and readable by anyone.

This follows the official GenLayer boilerplate patterns:
gl.Contract, TreeMap/u256 storage, @gl.public.write / @gl.public.view,
gl.nondet.exec_prompt inside gl.eq_principle.strict_eq.
"""

import json
from dataclasses import dataclass

from genlayer import *


@allow_storage
@dataclass
class Dispute:
    id: str
    creator: str
    claim_a: str
    claim_b: str
    evidence: str
    source_url: str
    has_resolved: bool
    # Stored as u256 because GenVM storage does not support plain int:
    # 0 = Claim A, 1 = Claim B, 2 = cannot decide (public API maps 2 to -1).
    winner: u256
    reasoning: str


class TruthCheckOracle(gl.Contract):
    disputes: TreeMap[str, Dispute]
    resolved_count: TreeMap[Address, u256]
    dispute_count: u256

    def __init__(self):
        self.dispute_count = u256(0)

    def _judge(self, claim_a: str, claim_b: str, evidence: str) -> int:
        """Ask the validator LLM which claim is more likely true.

        Consensus runs on the winner ONLY (strict_eq over a one-field
        JSON payload). Free-text reasoning can never match byte-for-byte
        across validators, so putting it inside the consensus payload
        makes every resolve end UNDETERMINED. The reasoning sentence
        stored on-chain is a deterministic template derived from the
        agreed winner instead.
        """

        def get_winner() -> str:
            task = f"""
You are an impartial judge. Two claims conflict. Read them and the
evidence, then decide which claim is more likely true.

Claim A: {claim_a}
Claim B: {claim_b}
Evidence: {evidence}

Respond in JSON only:
{{
    "winner": int // 0 if Claim A is more likely true, 1 if Claim B, -1 if the evidence cannot decide
}}
It is mandatory that you respond only using the JSON format above,
nothing else. Your output must be only JSON without any formatting
prefix or suffix, perfectly parsable by a JSON parser.
"""
            result = gl.nondet.exec_prompt(task, response_format="json")
            return json.dumps(result, sort_keys=True)

        verdict = json.loads(gl.eq_principle.strict_eq(get_winner))
        return int(verdict["winner"])

    def _reasoning_for(self, winner: int) -> str:
        if winner == 0:
            return "Claim A was judged more likely true based on the submitted evidence."
        if winner == 1:
            return "Claim B was judged more likely true based on the submitted evidence."
        return "The submitted evidence could not decide between the two claims."

    @gl.public.write
    def submit_dispute(
        self, claim_a: str, claim_b: str, evidence: str, source_url: str
    ) -> str:
        """Open a new dispute between two conflicting claims."""
        if not claim_a or not claim_b:
            raise Exception("Both claims are required")
        if claim_a == claim_b:
            raise Exception("Claims must conflict")

        dispute_id = f"dispute_{int(self.dispute_count)}"
        self.dispute_count = u256(int(self.dispute_count) + 1)

        dispute = Dispute(
            id=dispute_id,
            creator=gl.message.sender_address.as_hex,
            claim_a=claim_a,
            claim_b=claim_b,
            evidence=evidence,
            source_url=source_url,
            has_resolved=False,
            winner=u256(2),
            reasoning="",
        )
        self.disputes[dispute_id] = dispute
        return dispute_id

    @gl.public.write
    def resolve_dispute(self, dispute_id: str) -> dict:
        """Let GenLayer validators judge an open dispute.

        Returns the verdict dict: {"winner": int, "reasoning": str}.
        Anyone may call this; the caller pays the transaction fee.
        """
        if dispute_id not in self.disputes:
            raise Exception("Dispute does not exist")
        if self.disputes[dispute_id].has_resolved:
            raise Exception("Dispute already resolved")

        dispute = self.disputes[dispute_id]
        winner = self._judge(dispute.claim_a, dispute.claim_b, dispute.evidence)

        if winner not in (0, 1, -1):
            raise Exception("Invalid verdict from judge")

        dispute.has_resolved = True
        dispute.winner = u256(winner) if winner >= 0 else u256(2)
        dispute.reasoning = self._reasoning_for(winner)
        self.disputes[dispute_id] = dispute

        resolver = gl.message.sender_address
        if resolver not in self.resolved_count:
            self.resolved_count[resolver] = u256(0)
        self.resolved_count[resolver] = u256(int(self.resolved_count[resolver]) + 1)

        return {"winner": winner, "reasoning": dispute.reasoning}

    @gl.public.view
    def get_dispute(self, dispute_id: str) -> dict:
        """Read one dispute, resolved or not."""
        if dispute_id not in self.disputes:
            raise Exception("Dispute does not exist")
        d = self.disputes[dispute_id]
        return {
            "id": d.id,
            "creator": d.creator,
            "claim_a": d.claim_a,
            "claim_b": d.claim_b,
            "evidence": d.evidence,
            "source_url": d.source_url,
            "has_resolved": d.has_resolved,
            # Public API keeps -1 for "cannot decide" (stored as 2).
            "winner": -1 if int(d.winner) == 2 else int(d.winner),
            "reasoning": d.reasoning,
        }

    @gl.public.view
    def get_dispute_count(self) -> int:
        """How many disputes have been submitted so far."""
        return int(self.dispute_count)

    @gl.public.view
    def get_resolved_count(self, resolver_address: str) -> int:
        """How many disputes one address has resolved."""
        return int(self.resolved_count.get(Address(resolver_address), u256(0)))
