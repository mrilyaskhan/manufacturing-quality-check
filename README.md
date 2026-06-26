# Manufacturing Quality Check — Odoo 18 Module

A lightweight **quality control** module for Odoo Manufacturing — blocking a
production order from being marked "Done" until it passes its quality
checkpoints. No paid Quality app required.

![Manufacturing Quality Check Screenshot](static/description/screenshot.png)

## 🚀 Features

- Configurable **Quality Checkpoints** per product (or global, applied to all)
- One-click **"Generate Quality Checks"** on any Manufacturing Order
- **Pass / Fail** buttons restricted to the **Quality Inspector** group
- Fail reason + corrective action notes, logged to the chatter
- **"Mark as Done" blocked** automatically until all checks pass
- Dedicated **Quality** menu: all checks, failed checks, and checkpoint config
- Status badge (No Checks / Pending / All Passed / Has Failures) on the MO

## 🧩 Why this module?

Odoo's official Quality app is a separate paid module. Many small
manufacturers just need a simple pass/fail gate before releasing a
production order — this module delivers exactly that, built entirely on
top of the free `mrp` app.

## ⚙️ Installation

```bash
# 1. Copy the module into your Odoo addons path
cp -r mrp_quality_check /path/to/odoo/addons/

# 2. Update apps list & install
# Odoo > Apps > Update Apps List > search "Manufacturing Quality Check" > Install

# 3. Define checkpoints: Manufacturing > Quality > Checkpoints
```

## 🛠 Tech Stack

- Odoo 18 (Python, ORM, QWeb/XML views)
- `mrp` as base dependency
- Security groups, sequences, computed/related fields

## 📁 Module Structure

```
mrp_quality_check/
├── __init__.py
├── __manifest__.py
├── data/
│   └── quality_sequence.xml
├── models/
│   ├── __init__.py
│   ├── quality_checkpoint.py
│   ├── quality_check.py
│   └── mrp_production.py
├── security/
│   ├── quality_security.xml
│   └── ir.model.access.csv
└── views/
    ├── quality_checkpoint_views.xml
    ├── mrp_production_views.xml
    ├── quality_check_views.xml
    └── quality_menus.xml
```

## 👤 Author

**Ilyas Khan** — Odoo & Python Developer (4+ years experience)
Available for freelance Odoo customization, ERP integrations & automation.

## 📄 License

LGPL-3
