# STATE — 02 E-commerce (exemple fictif rempli sur le gabarit)
Dernière mise à jour : 2026-12-02 18:40 | Par : moneymaker | Ancienne version : .passations/2026-12-02_18h40/STATE-avant.md

## Reprise exacte
- Tâche en cours : fiche produit du boudin anti-courant d'air — demande : « fais-moi la fiche produit du boudin, prête pour Shopify » (l'utilisateur, 02/12)
- Plan :
  - [x] Prix fournisseur relevé — preuve : fiches/fournisseurs-2026-12-02.md, 3 offres
  - [>] Fiche produit : titre et 5 points forts écrits, description longue pas commencée
  - [ ] Photos : demander 4 visuels au fournisseur retenu
- Dernière action : `python outils/marge.py 4.10 19.90` -> « marge brute 11,32 € (56,9 %) »
- Fichiers touchés :
  - a_valider/fiche-boudin.md — fait : titre, 5 points forts — reste : À MOITIÉ, description longue (section 3)
- Prochaine action : écrire la section 3 de a_valider/fiche-boudin.md (150 à 200 mots) ; attendu : 3 paragraphes ; vérifier : `python outils/compter_mots.py a_valider/fiche-boudin.md` donne 150 à 200
- Ensuite : 1) relecture contrôleur de la fiche 2) message au fournisseur préparé (envoi par l'utilisateur)
- Ne pas refaire : relevé des prix (fiches/fournisseurs-2026-12-02.md, vérifié le 02/12)

## Objectif
Lancer la boutique le 05/01/2027 avec 3 produits d'un même univers. Session : fiche du boudin prête à coller dans Shopify. Terminé = fiche complète avec GO du contrôleur.

## Décidé
- DÉCIDÉ (l'utilisateur, 02/12) : boudin vendu 19,90 € — pourquoi : sous les 20 € des concurrents — écarté : 24,90 € (trop cher face aux 3 concurrents relevés)
- PROPOSÉ (non validé) : lot de 2 à 34,90 €
- HYPOTHÈSE : délai fournisseur de 8 jours (non confirmé)

## Demandes ouvertes
- « fais-moi la fiche produit du boudin, prête pour Shopify » (02/12) — état : en cours

## Pièges déjà rencontrés
- Le fournisseur B ne livre pas en France -> contournement : fournisseur A seulement

## Fichiers, liens et chiffres clés
- fiches/fournisseurs-2026-12-02.md — les 3 offres comparées
- Prix d'achat 4,10 € — VÉRIFIÉ (devis fournisseur A, 02/12)
- Marge brute 56,9 % — ESTIMÉ (hors pub et retours)

## Outils et connecteurs
- Shopify — fait : rien — reste : boutique à créer par l'utilisateur en janvier (aucun identifiant ici)

## Attend une validation
- Message au fournisseur : envoi par l'utilisateur (message à une personne)

## Questions ouvertes
- Lot de 2 à 34,90 € ? — à qui : moneymaker puis l'utilisateur

