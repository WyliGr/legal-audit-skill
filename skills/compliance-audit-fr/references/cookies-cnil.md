# Cookies, traceurs et consentement — CNIL/RGPD (cadre 2026)

## Cadre juridique
- **Art. 5(3) directive ePrivacy**, transposé par **art. 82 loi Informatique et Libertés** : consentement **préalable** à toute écriture **OU lecture** d'information dans le terminal, sauf 2 exceptions. S'applique même aux données non personnelles.
- RGPD : consentement art. 4(11) (libre, spécifique, éclairé, univoque, acte positif), art. 7 (preuve, retrait aussi simple que l'octroi), art. 13 (information).
- Conseil d'État 19/06/2020 : cookie wall non interdit en soi, mais CNIL vigilante.
- Textes : lignes directrices délib. 2020-091 ; recommandation 2020-092 **modifiée par délib. 2025-131** (version consolidée 16/01/2026) ; **session replay = consentement, aucune exemption (délib. 2026-114, 8/10/2026)**.

## Champ : bien plus que les cookies
Toute écriture OU lecture dans le terminal : cookies, pixels/web beacons, **localStorage/sessionStorage/IndexedDB**, identifiants publicitaires, fingerprinting, pixels dans e-mails. Les outils de rejeu de session (session replay, ex. rrweb/OpenReplay) exigent un consentement préalable **sans aucune exception**.

## Exceptions « strictement nécessaires » (art. 82)
- Traceur mémorisant le choix de consentement.
- Authentification + traceurs de sécurité (anti-robot).
- Panier d'achat, facturation.
- Personnalisation de l'interface (langue) si intrinsèque au service.
- Équilibrage de charge des équipements — PAS « équilibrage de l'audience ».
- Sites payants : limitation d'accès à un échantillon gratuit.

⚠️ Traceur multi-finalités dont une finalité est hors exemption = consentement requis.

## Règles de la bannière (recommandation 2020-092 mod. 2025-131)
1. **Aucun traceur soumis à consentement déposé ou lu avant le choix** (scripts bloqués/injection retardée). Poursuite de la navigation = refus.
2. Boutons « tout accepter » et **« tout refuser » équivalents (même niveau, même format)** au premier niveau. « Paramétrer » seul face à « accepter » ne suffit pas.
3. Pas de pré-cochage ; choix **par finalité**.
4. Pas de dark pattern (couleurs/formulations ambiguës sanctionnées) ; scroll, fermeture, X, slide bar ≠ consentement.
5. Information préalable : identité des dépositaires, finalités, conséquences acceptation/refus, retrait.
6. Mémorisation du choix ET du refus : **~6 mois** recommandés.
7. Retrait aussi simple que l'octroi, à tout moment (module « gérer mes cookies » permanent).
8. **Preuve du consentement** conservée (art. 7 RGPD).

## Mesure d'audience exemptée — attention, la liste n'existe plus
Conditions CUMULATIVES : finalité strictement limitée à la mesure d'audience du site, compte exclusif de l'éditeur, statistiques anonymes, aucun recoupement, aucune transmission à des tiers, **pas de suivi inter-sites** (identifiant commun à plusieurs sites = exemption perdue).

Le programme CNIL (2021-2025) a été remplacé par une **grille d'auto-évaluation fournisseurs** (PDF juillet 2025) ; la page des solutions évaluées a été **supprimée au 01/01/2026**. Historiquement : guides de config pour Matomo, AT Internet/Piano, Contentsquare, Abla, Beyable, SmartProfile, Wysistat. L'exemption n'a jamais été une liste blanche figée : c'est un faisceau de critères. **En cas de contrôle, documenter l'auto-évaluation et la config.**

## Durées (audience exemptée)
- Vie du traceur : **13 mois** max, sans prorogation automatique à chaque visite.
- Conservation des données collectées : **25 mois** max.
- Mémorisation du choix/refus : ~6 mois (pratique, pas un maximum légal).

## Par outil
| Outil | Situation |
|---|---|
| **Google Analytics** | Non exemptable (Google réutilise les données) + transferts hors UE → consentement préalable obligatoire, Consent Mode v2 (défaut denied). |
| **Matomo** | Exemptable SI configuré (auto-hébergé, params CNIL) — vérifier la config exacte. |
| **Plausible / Umami** | Pas de cookies ni stockage terminal → pas de bannière pour l'outil ; RGPD s'applique quand même (IP, etc.). |
| **Rybbit** | Idem Plausible pour le tracking de base. **MAIS** `rybbit.identify()` persiste un user ID en **localStorage** (doc web SDK) et le module **session replay (rrweb)** existe → ces fonctions = traceurs, **bannière obligatoire** si activées. Vérifier la config réelle. |
| **Session replay (tous)** | Consentement préalable, jamais exempté (délib. 2026-114). |

## Sanctions de référence
- Google 150 M€, Facebook 60 M€, Amazon 35 M€ (2022) : refus moins simple que l'acceptation.
- Google 325 M€ et SHEIN 150 M€ (01/09/2025) : traceurs déposés avant consentement, refus/retrait non effectifs.
- Plafond art. 82 : 20 M€ ou 4 % du CA mondial. Mises en demeure fréquentes contre des bannières trompeuses.

## Checklist d'implémentation technique
1. Bloquer avant consentement : aucun script soumis à consentement (pub, social, session replay, `identify()`) chargé avant le choix — injection retardée conditionnée à l'état de consentement ; bloquer aussi les requêtes réseau tierces (Shein sanctionné pour traceurs malgré refus).
2. Consent Mode v2 si GA/GTM : défaut `denied` avant interaction.
3. Inventaire complet : cookies ET localStorage/IndexedDB/fingerprint, y compris via scripts tiers.
4. Bannière conforme : 2 boutons équivalents, cases décochées, choix par finalité, info préalable complète.
5. Stockage du choix ET du refus ~6 mois (le cookie/localStorage de choix est lui exempté) ; horodater = preuve.
6. Module « gérer mes cookies » sur toutes les pages ; retrait = purge effective des traceurs + arrêt des nouvelles écritures.
7. Exemption analytics : activée seulement après vérification critère par critère (grille CNIL), config documentée.
8. Durées : 13 mois traceur / 25 mois données, purge programmée.
9. Transferts hors UE : l'exemption ne couvre pas les transferts (GA = problème récurrent ; privilégier UE/auto-hébergé).
