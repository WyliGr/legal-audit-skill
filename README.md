# compliance-audit-fr

Skill d'audit et de mise en conformité légale pour sites et applications web **France & Union européenne** — cadre juridique à jour 2026.

## Présentation

`compliance-audit-fr` est un skill agent qui guide l'audit puis la correction de la conformité légale, vie privée et accessibilité d'un projet web édité en France ou dans l'UE. Il couvre quatre piliers :

- **Mentions légales & LCEN** — obligations d'identification de l'éditeur aux articles 1-1 et 1-2 de la LCEN (issus de la loi SREN n° 2024-449 ; l'article 6-III est abrogé et ne doit plus être cité).
- **RGPD & vie privée** — politique de confidentialité (art. 13/14), durées de conservation précises, minimisation des données, droits des personnes, obligations e-commerce B2C (rétractation, médiateur de la consommation).
- **Cookies & traceurs CNIL** — recommandation 2020-092 modifiée par la délibération 2025-131, session replay soumis à consentement préalable sans exception (délib. 2026-114), grille d'auto-évaluation pour la mesure d'audience exemptée (2026).
- **Accessibilité numérique** — cible WCAG 2.1 AA, RGAA 4.1.2, et Acte européen d'accessibilité (EAA / directive (UE) 2019/882) applicable depuis le 28/06/2025 pour l'e-commerce B2C.

La méthode suit cinq étapes : état des lieux du repo existant, classification du site, audit données & tracking, audit des pages légales, audit accessibilité — avec un **rapport concis en livrable d'abord**, puis une implémentation progressive.

## Installation

### Via CLI

```bash
npx skills add WyliGr/legal-audit-skill
```

### Installation manuelle

Copiez le dossier `skills/compliance-audit-fr/` dans l'un des emplacements suivants :

| Outil | Emplacement |
|---|---|
| Claude Code | `~/.claude/skills/compliance-audit-fr` |
| Mistral Vibe | `~/.vibe/skills/compliance-audit-fr` |
| Antigravity | `~/.gemini/antigravity/skills/compliance-audit-fr` |
| Projet (partagé) | `.agents/skills/compliance-audit-fr` |

## Structure du dépôt

```
legal-audit-skill/
├── LICENSE
├── README.md
└── skills/
    └── compliance-audit-fr/
        ├── SKILL.md                    # Instructions principales du skill
        ├── references/
        │   ├── legal-pages.md          # Matrice pages par type de site, contenu détaillé, sanctions
        │   ├── cookies-cnil.md         # Règles traceurs, exemptions, checklist bannière, par outil
        │   ├── accessibilite.md        # Obligés, obligations, checklist par impact, outils
        │   ├── templates-legales.md    # Templates complets FR avec placeholders [À COMPLÉTER]
        │   └── sources.md              # Sources juridiques vérifiées
        └── scripts/
            └── typo-check.py           # Scan post-deploy des pages légales rendues
```

## Script de vérification typographique

`skills/compliance-audit-fr/scripts/typo-check.py` scanne des pages légales **rendues** (post-deploy) pour détecter :

1. **Mots collés aux éléments inline** — ex. `mot<a>`, `mot<strong>`, `</a>mot` (l'apostrophe française `l'<strong>` est tolérée).
2. **Adresses postales sur une seule ligne** — rue + code postal dans le même nœud texte sans `<br>`.

### Usage

```bash
python3 skills/compliance-audit-fr/scripts/typo-check.py https://site.fr/mentions-legales https://site.fr/confidentialite
```

Le script affiche les problèmes détectés par URL et retourne un code de sortie `1` si au moins un problème est trouvé, `0` sinon.

## Avertissement juridique

Ce skill est une **aide technique et méthodologique**. Il ne constitue **pas un conseil juridique** et ne remplace ni un avocat ni un délégué à la protection des données (DPO). Un audit automatisé d'accessibilité (axe-core, Lighthouse, etc.) ne couvre qu'environ 30-50 % des critères et **ne fait pas foi juridiquement** — une vérification humaine reste indispensable.

## Licence

MIT — voir le fichier [LICENSE](LICENSE).
