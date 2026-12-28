# Odoo Amount to Text (French)

[![Odoo 19](https://img.shields.io/badge/Odoo-19.0-714B67)](https://www.odoo.com)
[![tests](https://github.com/Junmodeste/odoo-amount-to-text-fr/actions/workflows/tests.yml/badge.svg)](https://github.com/Junmodeste/odoo-amount-to-text-fr/actions/workflows/tests.yml)
[![License: LGPL-3](https://img.shields.io/badge/License-LGPL--3-blue.svg)](LICENSE)

🇫🇷 [Français](#français) · 🇬🇧 [English](#english)

## Français

Le module `amount_to_text_fr` affiche le montant total en toutes lettres et en français sous le total des factures et des devis imprimés (PDF), et sous le montant des reçus de paiement.
Le franc CFA (XOF, XAF) s'écrit sans centimes (« Un million deux cent cinquante mille francs CFA ») ; les autres devises utilisent leurs libellés Odoo (« Mille deux cent trente-quatre euros et cinquante-six cents »).

![Facture](amount_to_text_fr/static/description/invoice.png)

### Prérequis

- Odoo 19 (Community ou Enterprise), modules `account` et `sale`
- Bibliothèque Python `num2words` (déjà présente dans l'image Docker officielle `odoo:19`)

### Installation

1. Copiez le dossier `amount_to_text_fr` dans votre chemin d'addons.
2. Redémarrez Odoo et mettez à jour la liste des applications.
3. Installez **Amount to Text (French)** : le montant en lettres apparaît sur les factures, devis et reçus de paiement imprimés.

Bons de commande fournisseur : le module complémentaire `amount_to_text_fr_purchase` (même dépôt) ajoute le montant en lettres sous le total du bon de commande imprimé. Il s'installe tout seul quand `amount_to_text_fr` et `purchase` sont installés ; copiez simplement son dossier à côté de `amount_to_text_fr`.

![Bon de commande](amount_to_text_fr_purchase/static/description/purchase_order.png)

Les libellés des devises (hors franc CFA) se modifient dans *Comptabilité > Configuration > Devises* (champs « Unité » et « Sous-unité »). Écrivez-les au pluriel, par exemple « Francs guinéens » pour le GNF : le module en déduit le singulier.

Si l'option native d'Odoo « Montant total de la facture en toutes lettres » est active, une facture en français n'affiche qu'une ligne, avec le texte de ce module. Une facture dans une autre langue garde les deux lignes.

### Versions supportées

Une branche par version d'Odoo : [`20.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/20.0), [`19.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/19.0) (cette branche), [`18.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/18.0), [`17.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/17.0). Tests automatisés (GitHub Actions) sur Odoo 19 Community (image `odoo:19`) + PostgreSQL 16, à chaque push.

### Licence

[LGPL-3](LICENSE)

### Auteur

Koffi Modeste Junior — [@Junmodeste](https://github.com/Junmodeste)

## English

The `amount_to_text_fr` module prints the total amount in French words below the total of printed invoices and quotations (PDF), and below the amount of payment receipts.
CFA franc (XOF, XAF) is written without cents ("Un million deux cent cinquante mille francs CFA"); other currencies use their Odoo unit labels ("Mille deux cent trente-quatre euros et cinquante-six cents").

![Quotation](amount_to_text_fr/static/description/quotation.png)

### Requirements

- Odoo 19 (Community or Enterprise), `account` and `sale` modules
- Python library `num2words` (already shipped in the official `odoo:19` Docker image)

### Installation

1. Copy the `amount_to_text_fr` folder into your addons path.
2. Restart Odoo and update the apps list.
3. Install **Amount to Text (French)**: the amount in words is printed on invoices, quotations and payment receipts.

Purchase orders: the companion module `amount_to_text_fr_purchase` (same repository) prints the amount in words below the total of printed purchase orders. It installs itself when `amount_to_text_fr` and `purchase` are installed; just copy its folder next to `amount_to_text_fr`.

Currency labels (except CFA franc) can be edited in *Accounting > Configuration > Currencies* ("Unit" and "Subunit" fields). Write them in the plural, for example "Francs guinéens" for GNF: the module works out the singular.

When Odoo's native option "Total amount of invoice in letters" is enabled, a French invoice prints a single line, with this module's wording. An invoice in another language keeps both lines.

### Supported versions

One branch per Odoo version: [`20.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/20.0), [`19.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/19.0) (this branch), [`18.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/18.0), [`17.0`](https://github.com/Junmodeste/odoo-amount-to-text-fr/tree/17.0). Automated tests (GitHub Actions) run on Odoo 19 Community (`odoo:19` image) + PostgreSQL 16 on every push.

### License

[LGPL-3](LICENSE)

### Author

Koffi Modeste Junior — [@Junmodeste](https://github.com/Junmodeste)
