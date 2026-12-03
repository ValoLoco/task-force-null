# Commander's Intent

**Mission slug:** `<slug>`  
**Objective:** One sentence end state.

## Success Criteria

- [ ] Criterion 1 (verifiable)
- [ ] Criterion 2

## Left Limits (must do)

-

## Right Limits (must not)

-

## PACE plan

Fill one row per critical dependency at mission start (see `brain/playbooks/pace.md`). Lead owns updates; operators consult on failure.

| Dependency | P (Primary) | A (Alternate) | C (Contingency) | E (Emergency) | Switch triggers (observable) | Active tier |
|------------|-------------|---------------|-----------------|---------------|------------------------------|-------------|
| LLM / inference | | | | | | P |
| Comms (TOC / human) | | | | | | P |
| Verify / CI | | | | | | P |
| (add rows) | | | | | | P |

Log tier changes in `logs/lead.log` using the format in `brain/playbooks/pace.md`.

## Notes

Link to human owner or external ticket if applicable.