# Pages légales — France (cadre 2026)

## Matrice type de site → pages

| Type de site | Mentions légales | Confidentialité | Politique cookies | CGU | CGV/rétractation | Médiateur conso |
|---|---|---|---|---|---|---|
| Blog perso sans collecte | Oui (ou anonymat, art. 1-1 II) | Non | Si traceurs | Non | Non | Non |
| Blog avec newsletter | Oui | Oui | Si traceurs | Reco | Non | Non |
| Vitrine pro | Oui | Si collecte (formulaire…) | Si traceurs | Reco | Non | Non |
| SaaS B2C (compte/free) | Oui | Oui | Oui | Reco | Oui si paiement (L221-5) | Oui si paiement |
| E-commerce B2C | Oui + info art. 19 LCEN | Oui | Oui | Reco | Oui (formulaire type + fonctionnalité rétractation) | Oui |
| UGC/hébergeur/plateforme | Oui | Oui | Si traceurs | Oui (DSA art. 14/16/17) | Non | Non |

## Cadre juridique
- **Loi SREN n° 2024-449 du 21/05/2024, art. 48** : l'obligation d'identification de l'éditeur n'est **plus à l'art. 6-III LCEN (abrogé)** mais aux **art. 1-1** (obligations) et **1-2** (sanction : 1 an + 75 000 € ; PM ×5). L'art. 6 réécrit ne vise que les services intermédiaires (hébergeurs, FAI, plateformes).
- Mentions Code de commerce absentes (R. 123-237) : contravention 4e classe.
- Tout modèle ou page citant « art. 6-III » est périmé — le corriger.

## Mentions légales — contenu obligatoire (art. 1-1 LCEN)
- **Personne physique pro** : nom, prénoms, domicile, téléphone ; RCS/RNE si immatriculée ; mention « EI ».
- **Personne morale** : dénomination, forme juridique, capital social, siège social, téléphone, RCS/RNE, TVA intracom. le cas échéant.
- **Communs** : directeur de la publication (= représentant légal de droit pour une PM) ; hébergeur (nom, adresse, téléphone) ; prestataires stockant des données le cas échéant (ajout SREN).
- **Anonymat** : possible UNIQUEMENT si édition non professionnelle (ne publier que nom+adresse de l'hébergeur, identité remise à l'hébergeur).
- ⚠️ Téléphone obligatoire — un e-mail seul ne suffit pas. E-mail de contact : fortement recommandé (réponse droits RGPD).

## Retrouver l'identité juridique de l'éditeur (quand l'utilisateur ne la fournit pas)
1. Chercher le SIREN/nom sur l'API officielle gratuite `https://recherche-entreprises.api.gouv.fr/search?q=<SIREN>` (JSON `results[]`, sans clé) : dénomination, nature juridique, siège social, dirigeants.
2. Recouper avec 2 annuaires commerciaux distincts pour le capital social et le greffe (ces champs ne sortent pas de l'API INSEE).
3. Distinguer le **siège social** (INSEE, obligation LCEN art. 1-1 pour une PM) de l'**adresse d'exercice/cabinet** — souvent deux adresses différentes : afficher le siège dans la section Éditeur et l'adresse d'exercice sous un libellé séparé.
4. Le **capital social est obligatoire** pour une personne morale (art. 1-1 LCEN + L232-1 C. commerce) — jamais pour une personne physique/EI. SIREN/SIRET : informatifs, à inclure quand connus.
5. Si l'identité reste introuvable ou ambiguë, laisser `[À COMPLÉTER]` — ne JAMAIS deviner une forme juridique ou un numéro.

## Politique de confidentialité — obligatoire dès la moindre collecte (RGPD art. 13/14)
Contenu minimum :
1. Identité + coordonnées du responsable de traitement ; DPO si désigné (sinon point de contact).
2. Finalités + base légale de chaque traitement.
3. Destinataires des données.
4. Transferts hors UE + garanties (CJP, TIA…).
5. **Durée de conservation précise par donnée** — « le temps nécessaire » seul = non conforme (CNIL, Doctissimo 380 k€).
6. Droits (accès, rectification, effacement, limitation, opposition, portabilité, retrait du consentement) + voie d'exercice.
7. Droit de réclamation CNIL.
8. Section cookies renvoyant vers la politique de cookies.

**DPO obligatoire** (art. 37) : organismes publics, suivi systématique à grande échelle, données sensibles à grande échelle.

## E-commerce (Code de la consommation + art. 19 LCEN)
- **L221-5** : info précontractuelle avant contrat (identité, prix, livraison, litiges, rétractation + **formulaire type R221-1** + **fonctionnalité de rétractation** L221-21).
- **Rétractation 14 jours** (L221-18) ; délai porté à **14 mois** si l'information manquait ; remboursement sous 14 jours (L221-24) ; sanctions L242-13 : 15 000/75 000 €.
- **Médiateur de la consommation : obligatoire pour tout B2C** (L612-1, L616-1/R616-1 — mention visible sur site + CGV) ; sanction L641-1 : 3 000/15 000 €.
- **Lien plateforme ODR à supprimer** (fermée le 20/07/2025, règl. (UE) 2024/3228).

## LCEN / DSA (surtout hébergeurs, pas éditeurs purs)
- Signalement contenus illicites : obligation des **hébergeurs** (LCEN art. 6-I-2° + DSA art. 16).
- Conservation données de connexion 1 an : hébergeurs/FAI uniquement (art. 6-II + décret 2021-1362).
- Droit de réponse : 3 jours, amende 3 750 € (art. 1-1, III).

## Idées reçues
1. « art. 6-III LCEN » — abrogé, remplacer par art. 1-1/1-2.
2. CGU obligatoires — jamais par un texte ; obligatoires *en pratique* seulement pour hébergeurs/plateformes (DSA).
3. Déclaration CNIL — supprimée depuis le RGPD (2018).
4. Bannière cookies toujours nécessaire — non, seulement hors exemptions.
5. Mentions légales « que pour les pros » — obligatoires aussi pour un blog perso (seule l'anonymisation est possible).
6. SIRET exigé par la LCEN — non : RCS/RNE.
7. Lien ODR — mort.
8. « Tous droits réservés » comme protection juridique — sans base légale.
9. Politique de confidentialité « que si on vend » — non : dès la moindre collecte (formulaire, newsletter).
10. E-mail seul dans les mentions — non : téléphone obligatoire.
