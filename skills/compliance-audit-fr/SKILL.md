---
name: compliance-audit-fr
version: 1.0.0
author: WyliGr
license: MIT
description: Use for RGPD/CNIL/LCEN/WCAG audits of a web project.
metadata:
  tags: [rgpd, cnil, lcen, cookies, accessibilite, wcag, rgaa, legal, france]
---

# Audit de conformité web France/UE — legal, privacy, accessibilité

## When to use
- Utilise quand on demande un audit ou une mise en conformité légale/privée/accessibilité d'un site ou d'une app web (mots-clés : RGPD, CNIL, mentions légales, cookies, consentement, WCAG, RGAA, contraste, alt, politique de confidentialité, CGU/CGV).
- Utilise quand un site collecte des données (formulaire, newsletter, compte) ou embarque des traceurs et qu'il faut décider bannière/pages.
- N'utilise PAS pour la sécurité applicative (OWASP, secrets) ni le SEO commercial — hors périmètre.

## Vue d'ensemble
Méthode complète pour auditer PUIS corriger un site web édité en France/UE. Cadre juridique à jour 2026 :
- Obligation d'identification de l'éditeur : **art. 1-1 et 1-2 LCEN** (loi SREN n° 2024-449). L'art. 6-III LCEN est **abrogé** — ne jamais le citer.
- Cookies : recommandation CNIL 2020-092 **modifiée 2025-131** ; session replay = consentement préalable sans exception (délib. 2026-114).
- Mesure d'audience : la « liste CNIL » des solutions exemptées n'existe plus (page supprimée au 01/01/2026) — c'est désormais une **grille d'auto-évaluation**.
- Accessibilité : EAA obligatoire depuis le 28/06/2025 pour l'e-commerce B2C (seuils art. L. 412-13 C. conso, PAS un simple « CA > 2 M€ »).

**Livrable d'abord : un rapport d'audit concis** (ce qui manque / non conforme / données trackées détectées / pages réellement nécessaires). PUIS implémentation étape par étape, sans casser l'existant. Placeholders `[À COMPLÉTER]` pour toute info légale inconnue (identité, adresse, RCS/SIRET, hébergeur, email, durées réelles).

## Méthode

### Étape 1 — État des lieux du repo d'abord
Sur un repo existant, chercher le travail de conformité DÉJÀ présent avant d'écrire quoi que ce soit : pages légales existantes (grep mentions/confidentialite/legal dans pages/ et layouts/), branche dédiée (feat/legal-*…), historique git. Auditer et corriger ce qui existe — ne jamais recréer des pages déjà bonnes, et ne jamais réécrire du contenu réel [À COMPLÉTER] déjà rempli. Vérifier aussi que les fichiers statiques (robots.txt, sitemap.xml) listent les pages légales.

### Étape 1bis — Classifier le site
Vitrine / SaaS / e-commerce / blog / UGC ? Paiement ? Collecte de données ? Traceurs ? → cette classification détermine la matrice des pages obligatoires (references/legal-pages.md). Ne crée QUE les pages réellement nécessaires ; ne crée pas de CGV/CGU « au cas où ».

### Étape 2 — Audit données & tracking (voir references/cookies-cnil.md)
1. Inventorier tout : cookies, localStorage/sessionStorage/IndexedDB, pixels, fingerprint, formulaires, API externes, analytics (GA/Matomo/Plausible/Umami/Rybbit), session replay, `identify()`.
2. Minimisation : signaler ou supprimer toute collecte non strictement nécessaire.
3. Bannière requise ? Seulement si traceur HORS exemptions (« strictement nécessaire »). Rybbit/Plausible/Umami de base : PAS de bannière (aucune écriture dans le terminal) mais le RGPD s'applique quand même. Bannière OBLIGATOIRE dès que `identify()` (localStorage), session replay, pub ou GA sont présents.
4. Si bannière : bloquer les scripts non essentiels AVANT consentement ; boutons « tout accepter » / « tout refuser » équivalents au premier niveau ; cases décochées par défaut, choix par finalité ; scroll/fermeture ≠ consentement ; mémoriser choix ET refus (~6 mois) ; module « gérer mes cookies » accessible partout ; conserver une preuve du consentement.

### Étape 3 — Audit pages légales (voir references/legal-pages.md)
- **Mentions légales : toujours** (anonymat possible seulement si éditeur non professionnel). Téléphone obligatoire ; c'est le n° **RCS/RNE**, pas le SIRET.
- **Politique de confidentialité : dès la moindre collecte** (art. 13 RGPD). Durées de conservation PRÉCISES — « le temps nécessaire » seul est non conforme (CNIL, Doctissimo 380 k€).
- **CGU : recommandées, jamais obligatoires** (aucun texte ne les impose).
- **Politique de cookies : seulement si traceurs soumis à consentement.**
- **CGV / rétractation / médiateur : uniquement B2C avec paiement.** Médiateur de la consommation OBLIGATOIRE pour tout B2C ; lien plateforme ODR à SUPPRIMER (fermée le 20/07/2025).
- Footer : liens vers toutes les pages présentes.

### Étape 4 — Audit accessibilité (voir references/accessibilite.md)
Cible **WCAG 2.1 AA** pour tous les sites. Obligé juridiquement ? (2 régimes : loi 2005 art. 47 CA ≥ 250 M€ ; EAA e-commerce B2C avec seuils salariés+CA). Checklist triée par impact utilisateur dans la référence. Un audit automatisé (axe-core, Lighthouse) ne fait jamais foi : ~30-50 % des critères seulement, les contrastes CSS/gradients et le clavier exigent un vrai passage.

### Étape 5 — Rapport puis implémentation
Rapport concis d'abord → implémentation progressive (pages, bannière, correctifs accessibilité), jamais une refonte. Si l'utilisateur demande explicitement d'« appliquer le skill » sur un repo, enchaîner rapport puis implémentation en un seul passage (pas d'attente de validation intermédiaire) ; sinon livrer le rapport et attendre le go. Chaque page légale = template references/templates-legales.md adapté au site réel (ne pas livrer des sections inapplicables). Terminer par build/lint du projet pour prouver que rien n'est cassé, puis commit conventionnel sur la branche de travail existante.

## Typographie des pages légales (bonnes pratiques — à appliquer sur toute rédaction/correction)
- Titres : h1 de page = **une seule taille au-dessus du corps** (~1.25rem pour un corps 16px), h2 ≈ taille du corps en gras. Jamais de gros titres display sur une page de contenu légal.
- Largeur de lecture : ~65-70ch (max-width ~680px), line-height ≥ 1.7, marges généreuses entre blocs — « un texte avec autant d'infos aussi compact, c'est indigeste ».
- Adresses postales : TOUJOURS en bloc multi-lignes (rue / CP+ville / pays) via `<address>` + `<br>`, jamais une ligne à virgules. Stocker rue, CP+ville et pays comme champs séparés dans le module d'identité légale.
- Espaces : aucun mot ne doit coller aux liens/gras/expressions — vérifier sur le HTML RENDU (sources ≠ preuve), via scripts/typo-check.py post-build.

## Pitfalls d'implémentation Astro (pages légales)
- **Espace perdu** : quand un texte finit une ligne et qu'un élément ou une expression ouvre la ligne suivante, Astro les concatène (« présentées.Éditeur », « sur<a> »). Mettre un `{" "}` explicite avant tout élément/expr qui suit du texte.
- **Scope ≠ slot** : le contenu passé en slot aux pages n'hérite PAS du style scoped du layout — styliser le corps légal (.legal-body h2/p/dl/dd…) en global (dans le layout racine), sinon les titres retombent sur les tailles globales du site.
- Vérifier la géométrie réelle au rendu (getComputedStyle sur h1/h2/max-width) après deploy, pas dans les sources.

## Idées reçues — à ne jamais reproduire
| Reçu | Réalité |
|---|---|
| « Art. 6-III LCEN » | Abrogé 2024 → art. 1-1/1-2 LCEN |
| CGU obligatoires | Aucun texte les impose |
| SIRET dans les mentions | C'est RCS/RNE (LCEN) ; SIRET ≠ obligation LCEN |
| Bannière cookies toujours requise | Seulement si traceurs hors exemptions |
| « Conservation : le temps nécessaire » | Insuffisant — durée précise exigée |
| Lien « litige ODR » | Plateforme fermée le 20/07/2025 |
| « Mon analytics est exempté car dans la liste CNIL » | Liste supprimée au 01/01/2026 — grille d'auto-évaluation à documenter |
| Cases consentement pré-cochées | Interdit (art. 4(11) RGPD, CNIL) |

## Hors France/UE
Le RGPD reste applicable si le public est en UE. Adapter les mentions LCEN/EAA au pays cible et le dire explicitement dans le rapport.

## Références
- references/legal-pages.md — matrice pages par type de site, contenu détaillé, sanctions
- references/cookies-cnil.md — règles traceurs, exemptions, checklist bannière, par outil
- references/accessibilite.md — obligés, obligations, checklist par impact, outils
- references/templates-legales.md — templates complets FR avec placeholders
- references/sources.md — toutes les sources vérifiées
- scripts/typo-check.py — scan post-deploy des pages rendues : mots collés aux liens/strong, adresses sur une ligne
