# Templates de pages légales — FR, placeholders [À COMPLÉTER]

Règles d'usage :
- Ne livrer que les pages réellement nécessaires (voir legal-pages.md) ; adapter au site réel, ne pas copier des sections inapplicables.
- Toute info légale inconnue = `[À COMPLÉTER]` visible. Ne JAMAIS inventer SIREN, adresse, hébergeur, durées.
- Renumerotation LCEN : citer **art. 1-1 LCEN** (jamais « art. 6-III »).
- CSS des pages : mêmes styles que le site (les pages légales doivent être accessibles aussi).
- Bonnes pratiques de rendu : titres max UNE taille au-dessus du corps (h1 ~1.25rem, h2 ~1rem) ; adresses postales en bloc multi-lignes (rue / code+ville / pays), jamais une seule ligne ; texte aéré — mesure ~680px, interlignage 1.8.

## 1. Mentions légales — personne physique (EI / pro)

```markdown
# Mentions légales

Éditeur du site : [Prénom NOM] (entreprise individuelle)
Adresse : [À COMPLÉTER]
Téléphone : [À COMPLÉTER]
Email : [À COMPLÉTER]
RCS/RNE : [À COMPLÉTER — n° + ville] · Mention « EI » [si immatriculée en tant qu'entreprise individuelle]
Responsable de la publication : [Prénom NOM]

Hébergeur : [À COMPLÉTER — ex. Ionos / OVHcloud]
Adresse : [À COMPLÉTER]
Téléphone : [À COMPLÉTER]

(Selon art. 1-1 de la loi n° 2004-575 du 21 juin 2004 pour la confiance dans l'économie numérique.)
```

## 2. Mentions légales — personne morale

```markdown
# Mentions légales

Éditeur : [Raison sociale] — forme [SAS/SARL/…] au capital de [X €]
Siège social : [À COMPLÉTER]
Téléphone : [À COMPLÉTER] · Email : [À COMPLÉTER]
RCS/RNE : [À COMPLÉTER] · TVA intracom. : [À COMPLÉTER — si applicable]
Directeur de la publication : [À COMPLÉTER]

Hébergeur : [À COMPLÉTER — nom]
Adresse : [À COMPLÉTER] · Téléphone : [À COMPLÉTER]
```

## 3. Mentions légales — site non professionnel (anonymat)

```markdown
# Mentions légales

Ce site est édité à titre non professionnel. Conformément à l'article 1-1, II de la loi n° 2004-575,
l'identité de l'éditeur a été communiquée à l'hébergeur.

Hébergeur : [À COMPLÉTER]
Adresse : [À COMPLÉTER] · Téléphone : [À COMPLÉTER]
```

## 4. Politique de confidentialité

```markdown
# Politique de confidentialité

Dernière mise à jour : [JJ/MM/AAAA]

## 1. Responsable du traitement
[À COMPLÉTER — nom/raison sociale] · [Adresse] · [Email] · [Téléphone]
DPO : [si désigné] / Sinon : contact vie privée : [À COMPLÉTER]

## 2. Données collectées, finalités, bases légales, durées
| Donnée | Finalité | Base légale | Durée de conservation |
|---|---|---|---|
| [ex. email] | [ex. répondre au formulaire de contact] | [ex. intérêt légitime] | [ex. 12 mois après dernier contact] |
| [ex. compte utilisateur] | [ex. fournir le service] | [ex. contrat — art. 6(1)(b)] | [ex. durée du compte + 12 mois] |
| [ex. données analytics] | [ex. mesurer l'audience] | [ex. consentement OU exemption CNIL] | [25 mois max] |

⚠️ « Le temps nécessaire » seul est NON CONFORME : durées précises par donnée (CNIL, Doctissimo 380 k€).

## 3. Destinataires
[À COMPLÉTER — sous-traitants : hébergeur, analytics… ; ex. « aucune transmission commerciale à des tiers »]

## 4. Transferts hors Union européenne
[Aucun / Si oui : liste + garanties — Clauses Contractuelles Types / décision d'adéquation]

## 5. Cookies et traceurs
[Renvoi vers la politique de cookies / « Ce site ne dépose aucun traceur nécessitant consentement »]

## 6. Vos droits
Accès, rectification, effacement, limitation, opposition, portabilité, retrait du consentement.
Exercice : [À COMPLÉTER — email de contact]. Réponse sous 1 mois (art. 12(3) RGPD).

## 7. Réclamation
Vous pouvez introduire une réclamation auprès de la CNIL (www.cnil.fr).
```

## 5. Politique de cookies

```markdown
# Politique de cookies

## Traceurs strictement nécessaires (exemptés de consentement)
[Ex. : mémorisation du choix de consentement, authentification, panier — art. 82 loi n° 78-17]

## Traceurs soumis à consentement
[Ex. : analytics avec consentement / publicité — sinon : « Ce site n'utilise aucun traceur soumis à consentement »]

## Durées
[13 mois max pour la mesure d'audience exemptée ; conservation des données 25 mois ; choix mémorisé ~6 mois]

## Gérer vos cookies
[Module « Gérer mes cookies » accessible en permanence — lien/position]
```

## 6. CGU (recommandées, jamais obligatoires)

```markdown
# Conditions générales d'utilisation

1. Objet — 2. Accès au service — 3. Propriété intellectuelle — 4. Responsabilité —
5. Données personnelles (renvoi politique de confidentialité) — 6. Liens tiers —
7. Modification des CGU — 8. Droit applicable et litiges
```
(Rédiger selon le service réel ; pour un SaaS avec compte, ajouter : suspension de compte, abus, SLA le cas échéant.)

## 7. CGV / rétractation — UNIQUEMENT si paiement (B2C)

```markdown
# Conditions générales de vente

## Prix et paiement — [monnaie, TVA, moyens de paiement]
## Livraison / délivrance — [délai, à défaut : 30 jours — art. L216-1]
## Droit de rétractation — 14 jours (art. L221-18)
Lien vers le formulaire type de rétractation (modèle annexe art. R221-1) [À COMPLÉTER — page ou PDF]
+ fonctionnalité de rétractation (art. L221-21) [À COMPLÉTER — formulaire en ligne]
## Remboursement sous 14 jours (art. L221-24)
## Litiges — médiateur de la consommation
Conformément à l'art. L616-1, [À COMPLÉTER — nom et site du médiateur référencé CECMC].
(NE PAS mettre de lien « plateforme ODR » : fermée le 20/07/2025.)
```
