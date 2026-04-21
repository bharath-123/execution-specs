"""
The Bogota fork introduces blob streaming via a ticket-based ahead-of-time
(AOT) propagation mechanism.

### Changes

- [EIP-XXXX: Blob Streaming][EIP-XXXX]

### Notes

- Blob transactions are classified as JIT (``max_fee_per_blob_gas >=
  blob_base_fee``) or AOT (``max_fee_per_blob_gas == 0``). JIT blobs pay the
  blob base fee at inclusion; AOT blobs pay at ticket purchase time via the
  ticket system contract.
- The header fields ``excess_blob_gas`` and ``blob_gas_used`` are removed.
  Blob fee state lives entirely in the ticket system contract at
  ``TICKET_CONTRACT_ADDRESS``.
- The ticket contract's ``buy_tickets``, ``get_fee``, and end-of-block
  ``system_call`` paths implement the fee accumulator update (including the
  EIP-7918 reserve price branch) in EVM.
- Depends on EIP-7732 (ePBS); the execution specs encode the EL-visible
  slice only. CL changes (gossip subnets, PTC availability, engine API)
  live in the consensus specification.

[EIP-XXXX]: https://hackmd.io/@gMH0wL_0Sr69C7I7inO8MQ/B125sCUtZx
"""

from ethereum.fork_criteria import ForkCriteria, Unscheduled

FORK_CRITERIA: ForkCriteria = Unscheduled(order_index=4)
