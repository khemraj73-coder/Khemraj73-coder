# Khemraj73-coder — Software Income Master Plan

Owner: Khemraj Bhattarai  
GitHub: https://github.com/Khemraj73-coder  
Contact: Khemraj73@gmail.com  
Primary income target: QAR 3,000–5,000/month (target, not a guarantee)

## Strategy

Build a small portfolio business around useful software rather than relying on GitHub stars or sponsorships alone. GitHub is the portfolio, source-control, issue-tracking, release and distribution hub. Revenue comes from paid licenses, implementation/customization, support, and optional community sponsorship.

## Revenue streams and initial monthly targets

These are planning targets, not forecasts or guaranteed earnings.

| Stream | Initial target | How it earns |
|---|---:|---|
| Pasal Khata licenses | QAR 1,200 | Paid desktop/business edition |
| Universal Retail ERP licenses and onboarding | QAR 900 | Retail software subscriptions, setup and support after commercial release |
| Freelance development | QAR 1,200 | Fixed-scope app, automation, bug-fix work |
| Customization/support | QAR 500 | Paid installation, migration and training |
| GitHub Sponsors | QAR 200 | Voluntary recurring support |
| **Total** | **QAR 4,000** | |

Sponsors and product sales are uncertain; early effort should focus on direct customer conversations and paid pilots.

## Product priorities

### 1. Pasal Khata — first commercial pilot
Target: small shops and traders in Nepal.
Positioning: offline-first Nepali ledger for customer/supplier balances, debit/credit, payments, transaction history and export.
Proposed tiers (validate with real customers):
- Free: core offline ledger for one device, limited support.
- Plus: NPR 1,499 one-time introductory license per device, including 12 months of updates.
- Business: NPR 2,999 one-time introductory license per device, including onboarding and 12 months of updates.
- Optional renewal/support: price after customer interviews.

Do not advertise tax certification, VAT compliance or government-approved invoices. Keep the existing disclaimer: this is a record-keeping aid, and users must verify tax treatment with a qualified accountant/IRD.

Commercial gates before taking payment:
- Complete data export/restore and test recovery.
- Verify Windows installer on clean Windows 10/11 machines.
- Add a transparent license/activation flow with offline grace period and clear device-transfer policy.
- Do not add telemetry or cloud sync without explicit opt-in and a privacy review.
- Publish a privacy policy, terms, refund policy, support contact and versioned changelog.
- Use a payment provider/account that explicitly supports the seller's actual country, business status and settlement bank. Never collect card details directly.

### 2. Universal Retail ERP — second commercial product\nTarget: independent retailers across grocery, wholesale, fashion, electronics, hardware and general retail.\nOffer: a multi-platform POS, inventory, purchasing, supplier/customer, cashbook and reporting system. Start with a tightly scoped retail MVP, then validate pricing and support costs with pilot shops. It is a separate product from Shuvam Recondition House.\nCommercial gates: dedicated repository, secure tenant model, offline sync and recovery tests, signed platform releases, privacy/terms/support policies, and country-eligible payment provider verification. Do not claim tax, pharmacy or fiscal compliance without jurisdiction-specific review.\n\n### 3. Recondition House — specialist second-hand vehicle and helmet business product
Target: independent recondition motorcycle/scooter dealers and helmet retailers in Nepal and other validated markets.
Positioning: individually tracked used vehicles, purchase/seller records, chassis/engine/registration identifiers, refurbishment costs, helmet SKU inventory, sales, customer dues, staff roles, attendance and payroll.
The owner's Shuvam Recondition House remains private software for the owner's own business. Recondition House is a separate product intended for other businesses.
Commercial gates: persistent data, tenant/branch isolation, secure authentication, server-side role permissions, audit log, vehicle-document privacy controls, invoice/payment workflows, backup/restore, platform installers and real-shop pilot acceptance. Do not claim ownership verification, roadworthiness or local legal compliance without appropriate professional review.

### 4. Freelance services
Offer only services that can be demonstrated by working repositories:
- Python desktop utilities and business apps
- Android app prototypes and QA
- Website fixes and small web apps
- GitHub Actions / CI setup and release automation
- Bug fixing, documentation and packaging

Start with small, fixed-scope jobs. Agree on scope, acceptance criteria, price, delivery date and payment milestones in writing.

### 5. Open-source sponsorship
Apply to GitHub Sponsors only after the public profile, project descriptions, sponsorship tiers, bank/tax details and two-factor authentication are ready. GitHub's published supported-region list includes Qatar, but the residence and payout-bank region must match. Eligibility and approval are not guaranteed.

### 6. Premium editions
Consider premium features for Type-Mala and Nepali Translit only after the free editions are stable, documented and have real users. Do not paywall core accessibility, safety, or basic interoperability features.

## 90-day execution roadmap

### Days 1–14: readiness
- Audit Pasal Khata code, tests, CI, installer and privacy claims.
- Define Free / Plus / Business feature boundaries.
- Add commercial documentation, support workflow and issue templates.
- Prepare demo screenshots and a short product walkthrough.
- Interview at least 10 potential shop owners; do not assume willingness to pay.

### Days 15–30: pilot
- Fix pilot-blocking bugs and verify clean installation.
- Recruit 3–5 pilot shops with informed consent.
- Track installation success, daily usage, backup/restore success, support time and willingness to pay.
- Do not claim production readiness until pilot evidence supports it.

### Days 31–60: first sales
- Publish a stable release only after release gates pass.
- Launch a simple product page and clear purchase/support process.
- Convert pilot feedback into fixes.
- Offer setup and training as a paid service.
- Publish a freelance portfolio with honest demos and scope examples.

### Days 61–90: repeatability
- Improve onboarding, license management and customer support.
- Expand Universal Retail ERP and Recondition House pilots only after their security, backup and release gates pass. Shuvam Recondition House remains an internal tool for the owner’s own motorcycle business and is not part of the commercial product portfolio.
- Apply for GitHub Sponsors if eligible.
- Review actual revenue, costs, refunds, support burden and conversion monthly.

## Weekly operating routine

- 3 focused sessions: product quality and releases.
- 2 sessions: customer outreach and product demos.
- 1 session: freelance proposals and follow-ups.
- 1 short review: sales pipeline, support issues, expenses and next week's priorities.

## Business metrics

Track:
- Qualified leads, demos, trials and paid conversions
- Revenue by product and service
- Refunds and payment fees
- Installation and activation success
- Active users and repeat usage (only with privacy-respecting measurement)
- Support hours per customer
- Crash/bug reports and backup restore success

## Non-negotiable safeguards

- Never commit API keys, signing keys, payment secrets or customer data.
- Keep personal and customer data private; collect the minimum necessary.
- Do not promise guaranteed income, tax compliance or unsupported features.
- Check local business, tax, consumer-protection and cross-border payment requirements before commercial launch.
- Keep an accessible free trial/demo and an honest changelog.
- Do not publish a paid release until tests and clean-machine installation checks pass.

## Current status

This plan is a starting operating document, not evidence that the products are commercially ready. The next step is a code and release audit of Pasal Khata, followed by a small customer pilot.
