# Example: Bug-Fix Report

## Investigation

- Expected: Saving a profile with an unchanged optional avatar retains the avatar.
- Actual: The avatar is removed when the form is saved without choosing a new file.
- Reproduction: Open a profile that has an avatar, edit only the display name, and save.
- Evidence: The client serializes the absent file field as `avatar: null`; the update handler treats `null` as a delete request.

## Root Cause and Fix

The update contract conflates an omitted value with an explicit delete. The fix omits `avatar` from the request when it was not modified, while retaining the existing explicit removal action. This preserves the server's delete semantics and makes the two actions distinct.

## Verification

- Focused request tests cover unchanged, replaced, and explicitly removed avatars.
- The original reproduction retains the avatar after saving a display-name-only change.
- A rendered UI check confirms the explicit removal control still removes the avatar.
