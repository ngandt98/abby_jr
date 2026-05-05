# User Guide project

Documentation project. Screenshots of admin / settings / dashboard UIs are the primary visual asset.

## Screenshot policy

**Whenever you take a screenshot of any settings / admin / dashboard page with Playwright MCP, you MUST apply the [`guide-screenshot`](.claude/skills/guide-screenshot/SKILL.md) skill.**

This applies to:
- Any `mcp__playwright__browser_take_screenshot` call where the captured page is a settings, admin, or dashboard UI – regardless of which product, app, or feature
- Any user request like "chụp ảnh", "screenshot", "capture", "take a picture of …" referring to such a screen
- Both single screenshots and batch captures

Raw `browser_take_screenshot` output is never the final deliverable – it must be wrapped in the gradient canvas defined by the skill before being saved or shown to the user.

Skip the skill **only** when the user explicitly asks for a raw / unstyled / original screenshot.
