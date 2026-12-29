# Kombinu Brand Tokens

Official public design tokens for [**Kombinu**](https://kombinu.com) (`@Kombinu-Angola`) — colors, WCAG AA `-ink` text contrast pairs, typography scale (`Montserrat` + `Rubik`), spacing, border radii, tactile 3D button shadows, and motion curves.

---

## Included Files

| File | Purpose |
| --- | --- |
| [`tokens.json`](./tokens.json) | Source-of-truth structured token catalog (color, typography, spacing, radius, shadow, motion). |
| [`tokens.css`](./tokens.css) | Ready-to-import CSS custom properties (`:root`) and typography utility classes. |
| [`index.html`](./index.html) | Zero-dependency interactive token explorer and tactile button preview. |
| [`scripts/validate_tokens.py`](./scripts/validate_tokens.py) | Automated validator checking JSON/CSS parity and WCAG AA contrast ratios on `-ink` tokens. |

---

## Quick Usage

### CSS Custom Properties

```css
@import "./tokens.css";

.primary-cta {
  font: var(--text-button);
  text-transform: uppercase;
  background: var(--primary-container);
  color: var(--on-primary);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-3d-primary);
  transition: transform var(--duration-press) var(--ease-out),
              box-shadow var(--duration-press) var(--ease-out);
}

.primary-cta:active {
  transform: translateY(4px);
  box-shadow: none;
}
```

### Accessibility Rule: `-ink` Tokens on Light Surfaces

Bright brand fills such as `secondary-container` (`#fed400`), `feedback-success` (`#58cc02`), and `feedback-error` (`#ff4b4b`) work well as surfaces or indicators, while small text and icons under `24px` on `#ffffff` or `#fbf9f8` must use their paired `-ink` tokens (`--brand-sunbeam-ink`, `--feedback-success-ink`, `--feedback-error-ink`, `--brand-sky-ink`) to maintain WCAG AA legibility.

---

## Core Brand Palette

| Token | Hex | Role |
| --- | --- | --- |
| `--primary` | `#00418d` | Deep brand blue for headlines, links, and secondary actions on light grounds |
| `--primary-container` | `#1658b3` | Primary brand fill and selected borders |
| `--brand-ocean-shadow` | `#0d3c88` | 4px tactile bottom offset for primary 3D buttons |
| `--secondary-container` | `#fed400` | Energetic Yellow highlights, active step markers, cover accents |
| `--surface-ink` | `#0b1215` | High-impact dark hero surface |
| `--surface` | `#fbf9f8` | Default warm off-white page surface |
| `--surface-canvas` | `#ffffff` | Pure white cards, inputs, and navigation surfaces |
| `--surface-forest` | `#163300` | High-trust dark green surface paired with `--feedback-success` |

---

## Validation

Run the built-in contrast and token parity validator locally:

```bash
python scripts/validate_tokens.py
```

---

## Sobre este Repositório (PT-AO)

Este repositório reúne os tokens públicos do sistema de design da **Kombinu** (`kombinu.com`), incluindo paleta oficial, pares de contraste acessível (`-ink`), tipografia (`Montserrat` 700/800 e `Rubik` 500/700), espaçamento na grelha de `4px`, raios, sombras táteis de botões 3D e curvas de movimento.

<sub>Elevando o aprendizado, superando barreiras.</sub>
