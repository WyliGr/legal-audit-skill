# Accessibilité — France/UE (cadre 2026)

## Qui est juridiquement OBLIGÉ — 2 régimes

**Régime 1 — Loi 2005-102 art. 47 + décret 2019-768 (RGAA 4.1.2, 106 critères)**
- Personnes morales de droit public ; délégataires de service public ; **entreprises privées dont le CA annuel en France (moyenne des 3 derniers exercices) ≥ 250 M€**.
- Obligations concrètes : audit RGAA 4.1.2 (échantillon représentatif : accueil, contact, mentions, page accessibilité, plan, aide, authentification, 1 page par type de service, processus complets, 1 document par type) ; **déclaration d'accessibilité au modèle officiel DINUM** (état de conformité, %, contenus non accessibles + alternatives, base de test, contact, voies de recours Défenseur des droits) ; **mention sur la page d'accueil** « Accessibilité : totalement / partiellement (≥ 50 %) / non conforme » cliquable vers la déclaration ; **page /accessibilite** accessible partout (déclaration + SPAN schéma pluriannuel + plan d'actions annuel).

**Régime 2 — Acte européen d'accessibilité (EAA, directive (UE) 2019/882)**, via art. L. 412-13 C. conso + décret 2023-931, **applicable depuis le 28/06/2025** :
- Services visés : **e-commerce B2C** (dès qu'une transaction est initiée/négociée/conclue en ligne), banque conso, comms électroniques, médias A/V, transport de voyageurs, livres numériques.
- **Seuils (exemptées si : moins de 10 salariés ET (CA annuel OU bilan ≤ 2 M€))** — les conditions se CUMULENT : 5 salariés + 5 M€ de CA = OBLIGÉ ; 15 salariés = OBLIGÉ quel que soit le CA. Pas un simple « CA > 2 M€ ».
- Référentiel : **EN 301 549** (WCAG 2.1 AA + plus). Contrôle : DGCCRF. Sanctions : contraventions 5e classe — 1 500 € / 7 500 € PM, cumulables par service et obligation. Transitoires jusqu'au 28/06/2030 pour services préexistants.
- Obligation e-commerce : **information du consommateur sur la conformité** (description du service, norme, exceptions, dérogations + alternatives, contact — France Num recommande une page reprenant art. D412-57).

## Pour tout le monde (bonne pratique, cible WCAG 2.1 AA)
Outils gratuits DINUM : Diagnostic Flash, checklists formulaires/dev, **Ara** (rapport + déclaration). « Un peu accessible » n'existe pas juridiquement : soit conforme, soit non.

## Critères WCAG 2.1 AA les plus impactants
- **1.1.1 Alt** : alt descriptif sur toute image informative ; `alt=""` sur les décoratives ; SVG informatif = `role="img"` + aria-label.
- **1.4.3 / 1.4.11 Contrastes** : texte ≥ **4.5:1** (3:1 si texte large ≥ 18 pt ou 14 pt gras) ; composants UI, états focus/hover/erreur, graphiques ≥ **3:1**. Contraste = n°1 des échecs constatés (WebAIM Million).
  - **Méthode fiable** : extraire les couleurs `:root` du CSS et calculer les ratios par programme (formule WCAG : luminance relative = 0.2126·R'+0.7152·G'+0.0722·B' avec R' = c/12.92 si c≤0.03928 sinon ((c+0.055)/1.055)^2.4, ratio = (Lhaut+0.05)/(Lbas+0.05)) — pas à l'œil.
  - **Piège** : tester chaque couleur de texte contre CHAQUE surface sur laquelle elle se pose (bg, surface, raised, fond d'input…) — un token passe sur un fond et échoue sur un autre (cas typique : placeholder/hint d'un champ de formulaire posé sur la surface « raised »). Choisir le remplacement au ratio ≥ 4.9:1 sur le pire fond pour garder une marge.
- **1.3.1 Structure** : h1→h6 sans saut de niveau, h1 unique ; HTML sémantique (header/nav/main/footer/button, listes, th/scope).
- **2.1.1 Clavier** : tout opérable au clavier, aucun piège de focus (modales, carrousels, date-pickers).
- **2.4.7 Focus visible** : indicateur sur chaque élément interactif (souvent cassé par `outline: none` sans remplacement).
- **3.3.1/3.3.2/3.3.3 Formulaires** : labels liés (`<label for>`), erreurs en TEXTE (pas la couleur seule) près du champ, suggestion de correction.
- **4.1.2 Name/role/value** : aria-label sur boutons icônes, états exposés (expanded, checked).
- WCAG 2.2 n'est PAS le socle RGAA 4.1.2 en 2026, mais 2.4.11 (focus non masqué) et 2.5.8 (taille des cibles) anticipent EN 301 549 v3.2.1.

## Limites des audits automatisés
- `title`, meta description, JSON-LD/schema.org servent le SEO/l'IA mais ne prouvent AUCUNE conformité.
- Un scrape texte ne voit pas les alt manquants, les contrastes (CSS calculé, gradients, images de fond), les états hover/focus, le contenu injecté en JS (SPA).
- Automates (axe-core, Lighthouse, WAVE) : ~30-50 % des critères seulement. Vérifications clavier (2.1.1) et formulaires (3.3.2) exigent navigation réelle. **L'audit automatisé ne fait jamais foi juridiquement.**
- Murs anti-bot (Cloudflare/CAPTCHA) bloquent les agents → fallback navigateur réel.

## Outils
Assistant RGAA (extension navigateur), **Ara** (DINUM, open source), axe-core / axe DevTools, Lighthouse, WAVE, Colour Contrast Analyser (TPGi), Palette (agne.me), WebAIM contrast checker. Tests manuels : NVDA+Firefox / VoiceOver+Safari (base de référence RGAA) + navigation clavier seule.

## Checklist d'audit — triée par impact utilisateur réel
1. **Clavier seul** (2.1.1) : tout atteignable/actionnable, aucun piège, ordre de tabulation logique.
2. **Modales** : focus capturé puis restitué, Esc ferme.
3. **Focus visible** (2.4.7) sur chaque élément interactif.
4. **Formulaires** (3.3.1/3.3.2) : labels liés, erreurs en texte près du champ, aria-live/aria-describedby.
5. **Intitulés accessibles** (4.1.2) : boutons icônes aria-label, liens explicites (« lire la suite de… »).
6. **Alt** (1.1.1) : informatifs décrits, décoratifs `alt=""`, graphiques data doublés d'un texte/tableau.
7. **Contraste texte** 4.5:1 / 3:1 large (1.4.3).
8. **Contraste UI** 3:1 (1.4.11) : bordures de champs, états focus, icônes.
9. **Titres + landmarks + skip link** (1.3.1, 2.4.1) : h1 unique, hiérarchie sans saut.
10. **HTML sémantique** : `<button>` pas `<div onclick>`, liens réels, listes, tableaux th.
11. **Zoom 200 % / responsive** (1.4.4) : pas de perte de contenu.
12. **Tunnels transactionnels** (obligés e-commerce) : compte, panier, paiement, réclamation opérables clavier + lecteur d'écran (EAA art. D412-57).
13. **Documents téléchargeables** accessibles (PDF/bureautique post-23/09/2018).
14. **Si obligé** : mention accueil + page /accessibilite (déclaration + SPAN + plan) + contact réclamation — vérifiable mécaniquement.
