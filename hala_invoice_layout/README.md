# Hala Tax Invoice Layout (Odoo 17 / 18 / 19)

A bilingual English/Arabic, ZATCA-ready layout for **customer invoices and credit notes**.
Vendor bills and quotations are not changed.

It is a *data-only* module (XML + CSS + one image, no Python), so it installs on
**Odoo Online** as well as Odoo.sh and on-premise.

## What it prints
- "TAX INVOICE / فاتورة ضريبية" (or "SIMPLIFIED TAX INVOICE" when the customer has no VAT number,
  "TAX CREDIT NOTE" for credit notes), number, seller VAT and CR.
- Bill-to and Seller cards with VAT / CR, optional Arabic names.
- Key facts strip: invoice date, supply date, due date, customer PO (the invoice *Reference* field),
  payment terms, currency.
- Line table with bilingual headers: #, description, qty, unit price, (discount), taxable amount,
  VAT %, VAT amount, total incl. VAT.
- ZATCA QR code on page 1 next to the totals (uses Odoo's own `l10n_sa_qr_code_str`).
- Amount in words in English and Arabic (Arabic needs the Arabic language activated).
- SAR equivalents of taxable amount, VAT and total when the invoice is in another currency.
- Bank details as text (from the invoice's *Recipient Bank*), invoice terms, signature lines
  (optional signature image uploaded on each invoice, Signature tab),
  footer with page X of Y.

## Before installing (5 minutes of data clean-up)
1. **Company name**: Settings > Companies. The name on the invoice must be the VAT-registered
   legal name (Hala Material Handling Company). Put the Hala logo as the company logo.
2. **Company address**: fill Street, District (Street 2), City = Al Khobar, ZIP = 34627, and the
   Saudi building number field. Today the city prints as "Al Zulfi" and "6917" appears next to the
   country.
3. **Arabic**: Settings > Languages > activate Arabic (needed for the Arabic amount in words). Then in
   Accounting > Configuration > Currencies > SAR, set the Arabic translation of the unit/subunit
   labels to ريال / هللة, otherwise the Arabic words say "Riyal" and "Halala" in English.
4. **Bank account**: Accounting > Configuration > Bank Accounts. Set holder name, bank (with
   SWIFT/BIC) and put the IBAN as the account number. Remove the old image footer from
   Settings > Document Layout.
5. **VAT tax name**: rename "Sales Tax 15%" to "VAT 15%".
6. **Customers**: fill VAT number, CR / additional ID, and a clean national address
   (building no., street, district, city, postal code).

## Install

### Odoo Online (SaaS) or any edition, no developer needed
1. Activate developer mode (Settings > scroll down > Activate the developer mode).
2. Apps > **Import Module** (menu appears in developer mode) > upload `hala_invoice_layout.zip` > tick "I accept the risk" > Import.
3. Open any customer invoice > Print > Invoices.

### Odoo.sh / on-premise
1. Copy the `hala_invoice_layout` folder into your custom addons path (or the Odoo.sh repo).
2. Restart Odoo, Apps > Update Apps List, search "Hala Tax Invoice Layout", Install.

### Changing it later
- Colours: `static/src/css/hala_invoice.css` (brand blue and red at 60% strength: #828CB6 table header, #DE837F total row).
- Second logo (top right): replace `static/img/division_logo.png`.
- Wording / sections: `reports/report_invoice.xml`. With Studio (Enterprise) you can also edit
  the template visually after installing.
- To undo: uninstall the module. Invoices go back to the standard Odoo layout.

## Notes
- Works alongside the Saudi localisation and ZATCA e-invoicing (`l10n_sa`, `l10n_sa_edi`):
  the QR code, XML and submission are untouched, only the PDF look changes.
- Tested on Odoo 17.0, 18.0 and 19.0 (Community, with `l10n_sa`). Enterprise and Odoo.sh use the
  same templates, but try it on a staging branch before going live.
- The empty `__init__.py` is required: Odoo 19 ignores module folders without one.
