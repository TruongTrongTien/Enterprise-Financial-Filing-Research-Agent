# Empty, Loading, And Error States

## Goal

Define expected UI states across the chat workspace.

## Empty States

- **Empty thread (first visit):** an `chat-turn-assistant` intro card with a short welcome and 2–3 suggested seed prompts. No banner, no separate empty screen.
- **Empty trace panel:** placeholder text in `{colors.ink-mute}` — "Steps will appear here when the agent runs."
- **Empty memory panel:** placeholder rows reading "—" with the `ink-mute` token. Layout stays stable so the panel does not jump on first response.
- **Empty Recent list:** the heading "RECENT" stays visible; below it, one muted line "No conversations yet."

## Loading States

- **Composer submit pending:** Send button label switches to "Thinking…" and the button becomes non-interactive; textarea stays editable but no second submit is accepted.
- **Assistant streaming:** a placeholder `chat-turn-assistant` card appears immediately under the user turn, with a pulsing 2px dot in `{colors.surface-violet-soft}`. Prose fills in incrementally.
- **Trace progression:** each `trace-step-card` mounts in pending state (neutral pill + ellipsis), upgrades to running (info pill), and resolves to done (success pill) or error.
- **Memory refresh:** rows fade their values from old to new without unmounting the row.

## Error and Edge States

- **Network or backend failure:** the placeholder assistant card is replaced by an assistant card with an error pill and a one-line message ("Couldn't reach the API. Check the backend service and the API base URL."). Send button re-enables.
- **Insufficient evidence:** rendered as a normal assistant turn with a `pill-status` "Confidence · Low" and an explicit limitations list. Not treated as an error.
- **Invalid filing reference:** assistant turn says the requested filing isn't ingested and lists currently available filings. No banner.
- **Provider error from upstream (Azure OpenAI):** same shape as network error, but the message names the provider and suggests checking environment variables.
- **Validation error in composer:** none in MVP — the composer accepts any non-empty text.

## Key Decisions

- Errors live inside the conversation thread, not as global banners. The chat is the surface of truth.
- Insufficient evidence is an analytical outcome, not an error.

## Assumptions

- Backend returns structured error responses with a code and a human-readable message.

## Risks

- Mixed empty/loading transitions can flicker; implementations should reserve panel heights to avoid layout shift.

## Impact On Later Stages

- Frontend implementation should model the chat turn as a discriminated union: `user` | `assistant-prose` | `assistant-error` | `assistant-pending`.
- Manual verification checklist must cover the streaming, error, and insufficient-evidence states.
