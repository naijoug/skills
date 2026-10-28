## Brief Template

```text
Use case: ui-mockup
Asset type: high-fidelity <desktop/web/mobile> application redesign
Input image: <existing screen or "no screenshot; use the content inventory below">
Product identity: <product name and domain>
Primary request: Create a production-quality redesign direction named "<Direction Name>". Make <hero task> the hero task.
Target dimensions: exactly <width> x <height> <surface>. No browser chrome, device frame, wallpaper, or presentation mockup.
User goal: <one sentence>.

Layout: <navigation width and role>. <main composition>. <detail/inspector/reading region>. <primary action>. <where secondary actions live>.

Content: <exact labels, counts, selected item, states, metadata, nearby rows, tabs, date anchor>.

Visual system: <theme, palette roles, typography, spacing, density, border/elevation rules>.

Hierarchy: <what leads, what supports, what stays quiet>.

Constraints: <hard output constraints>.
Avoid: <known failure modes>.
```

## Decision Table

| Situation | Direction choice | Prompt emphasis |
| --- | --- | --- |
| Users browse many items and compare states | Library / catalog direction | Search, grouped list, selected preview, category/source filters |
| Users jump quickly between commands or records | Command workspace direction | Prominent command search, dense result list, keyboard focus, shortcut hints |
| Users need to understand one selected artifact | Reference / reading direction | Reading canvas, document width, metadata, quiet tabs, one primary action |
| Current UI feels noisy | Simplification direction | Remove duplicated notices, merge secondary actions, reduce equal-weight controls |
| Generated mocks keep inventing features | Grounded redesign direction | Exact content inventory, forbidden fake metrics, preserve workflow line |

## Quality Gate

Before accepting a generated mockup or handing off the prompt, check:

- The target dimensions and surface are respected.
- The selected product, item names, status labels, paths, and dates match the brief.
- The hero task is visually dominant.
- There is exactly one primary action unless the workflow requires otherwise.
- Secondary actions are present but quiet.
- The mockup does not invent dashboards, fake analytics, marketing imagery, or unrelated product areas.
- The screenshot can be explained as an evolution of the real current UI.

## Handoff Block

```markdown
- Direction name:
- Input reference:
- Hero task:
- Required content preserved:
- Main constraints:
- Avoid-list:
- Generated outputs reviewed:
- Decision: Continue / Revise prompt / Discard direction
```
