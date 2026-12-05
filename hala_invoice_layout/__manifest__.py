{
    "name": "Hala Tax Invoice Layout",
    "summary": "Bilingual (English/Arabic) ZATCA-ready tax invoice layout for Hala Material Handling Company",
    "description": "Bilingual English/Arabic tax invoice and credit note layout with ZATCA QR code. See README.md for setup.",
    "version": "19.0.1.11.0",
    "category": "Accounting/Localizations",
    "license": "LGPL-3",
    "author": "Hala Material Handling Company",
    # Data-only module (no Python): can be installed on Odoo Online via
    # Apps > Import Module, as well as on Odoo.sh / on-premise.
    "depends": ["account"],
    "data": [
        "data/fields.xml",
        "data/company_data.xml",
        "data/paperformat.xml",
        "views/res_partner_views.xml",
        "reports/hala_layout.xml",
        "reports/report_invoice.xml",
    ],
    "assets": {
        "web.report_assets_common": [
            "hala_invoice_layout/static/src/css/hala_invoice.css",
        ],
    },
    "installable": True,
    "application": False,
}
