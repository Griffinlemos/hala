{
    "name": "Hala Pack UAE Tax Invoice Layout",
    "summary": "Bilingual (English/Arabic) UAE tax invoice layout for Hala Pack Goods Wholesalers Co. L.L.C",
    "description": "Bilingual English/Arabic UAE tax invoice with TRN, AED equivalents for foreign-currency invoices, signature and proforma title. Separate from the Saudi hala_invoice_layout app.",
    "version": "19.0.1.0.0",
    "category": "Accounting/Localizations",
    "license": "LGPL-3",
    "author": "Hala Pack Goods Wholesalers Co. L.L.C",
    # Data-only module (no Python): can be installed on Odoo Online via
    # Apps > Import Module, as well as on Odoo.sh / on-premise.
    "depends": ["account"],
    "data": [
        "data/fields.xml",
        "data/paperformat.xml",
        "data/company_data.xml",
        "views/res_company_views.xml",
        "reports/halapack_layout.xml",
        "reports/report_invoice.xml",
    ],
    "assets": {
        "web.report_assets_common": [
            "halapack_invoice_layout/static/src/css/halapack_invoice.css",
        ],
    },
    "installable": True,
    "application": False,
}
