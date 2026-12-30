## Summary
<!-- What changed, and why is it needed? -->

Closes #<!-- issue number, or delete this line -->

## Type of change
- [ ] Bug fix
- [ ] Feature
- [ ] Refactor (no behavior change)
- [ ] Docs or chore
- [ ] Breaking change (describe the impact below)

## Changes
<!-- List the key changes so reviewers know where to look. -->
-

## Testing
<!-- Commands run, manual steps, and their results. -->

```
python -m pytest tests
```

## Screenshots
<!-- For UI changes, add before and after images. Otherwise write "N/A". -->

| Before | After |
| ------ | ----- |
|        |       |

## Checklist

### General
- [ ] I reviewed my own diff
- [ ] `python -m pytest tests` passes
- [ ] No secrets, debug output, or unrelated changes are included
- [ ] README and `requirements.txt` are updated if needed

### Backend (if changed)
- [ ] Tests are added or updated, with external API calls mocked
- [ ] Input is validated, and errors return a clear message and status code
- [ ] Outbound requests set a timeout
- [ ] `/api/weather` response changes are reflected in `static/js/app.js`

### Frontend (if changed)
- [ ] Checked at desktop and mobile widths
- [ ] Loading, empty, and error states still work
- [ ] Usable with a keyboard, with labels for new controls
- [ ] No errors in the browser console

## Risks and notes for reviewers
<!-- Trade-offs, follow-ups, rollback concerns, or areas needing extra attention. -->
