# Research: Employee Ledger Desktop App

## Decision 1: Use Python 3.12 with Tkinter for the desktop UI

**Decision**: Build the desktop app with Python 3.12 and Tkinter.

**Rationale**: Python 3.12 is available in the workspace, and Tkinter imports
successfully without extra installation. This keeps the app lightweight,
offline-friendly, and simple to distribute for a single local user.

**Alternatives considered**:
- Electron: rejected because it adds substantial packaging and runtime overhead
  for a very small single-user tool.
- Tauri: rejected because it would introduce a more complex toolchain than the
  feature needs.
- PySide or PyQt: rejected because they add larger dependencies and packaging
  complexity compared with the built-in toolkit.

## Decision 2: Use SQLite as the source of truth and CSV as the sharing format

**Decision**: Store operational data in a local SQLite file and export filtered
results to CSV for Excel-compatible review and backup.

**Rationale**: The user wants a simple desktop app and is comfortable with
Excel-based workflows. SQLite provides reliable local queries, filtering, and
history tracking while CSV export keeps the data usable in Excel without making
Excel files the live database.

**Alternatives considered**:
- Excel workbook as the primary database: rejected because enforcing balances,
  settlement rules, and history integrity is harder in sheet-based storage.
- JSON files: rejected because filtering, transaction lookup, and incremental
  updates become awkward as records grow.
- PostgreSQL or another server database: rejected because single-user local
  usage does not justify a separate service.

## Decision 3: Model settlements as separate records tied to a transaction

**Decision**: Keep original transactions immutable in intent and record full or
partial settlements as separate linked entries.

**Rationale**: This preserves a clean audit trail, supports partial settlement,
and makes it easy to explain how an open amount changed over time.

**Alternatives considered**:
- Overwriting the transaction's original amount or status only: rejected because
  it hides the settlement history.
- Creating one giant running-balance table only: rejected because it loses the
  distinction between the original obligation and later resolution events.

## Decision 4: Support manual receipt references first, file attachment second

**Decision**: Treat receipt evidence as optional metadata that can be either a
manual reference or a local file path.

**Rationale**: The user already works with physical receipts and wants a simple
workflow. Manual references keep the app useful from day one, while a local file
path leaves room for later attachment support without making it mandatory.

**Alternatives considered**:
- Mandatory scanned attachments: rejected because it would slow down entry and
  add unnecessary friction.
- No receipt evidence field at all: rejected because it weakens traceability for
  reimbursements and debt settlement.

## Decision 5: Keep corrections explicit instead of silent

**Decision**: Allow transaction edits while storing modification timestamps and
visible correction context.

**Rationale**: The spec requires simple correction capability without losing the
ability to understand what changed. This balances simplicity with auditability.

**Alternatives considered**:
- Disallow edits entirely: rejected because data-entry mistakes are realistic in
  a bookkeeping workflow.
- Full event-sourcing for all edits: rejected because it adds complexity beyond
  the scope of this local app.

## Decision 6: Define UI contracts and export contracts instead of network APIs

**Decision**: Capture user-facing workflow contracts in markdown documents under
`contracts/`.

**Rationale**: This is a desktop app with no public web API. The most useful
contract artifacts are screen-level interactions and the exported CSV schema.

**Alternatives considered**:
- OpenAPI contracts: rejected because the feature does not expose HTTP endpoints.
- No contracts at all: rejected because the planning workflow expects explicit
  design contracts and the CSV format needs to remain stable.
