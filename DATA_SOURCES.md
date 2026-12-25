# Catalogue sources and use

## Occupation source

Career Compass maps occupation names and O*NET-SOC identifiers from the **O*NET 31.1 Database by the U.S. Department of Labor, Employment and Training Administration (USDOL/ETA)**. O*NET database material is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/), subject to the [O*NET database licence and attribution terms](https://www.onetcenter.org/license_db.html).

Required attribution: “O*NET 31.1 Database by USDOL/ETA.” The app provides the mapped O*NET-SOC code and links each record to its O*NET occupation profile. The record descriptions, interests, activity tags, planning bands, India education-route notes, and learning prompts are adapted or authored for this application and should not be read as verbatim O*NET occupational requirements. USDOL/ETA has not approved, endorsed or tested these modifications.

`sample_data/careers.json` includes attribution metadata. It is generated from the auditable role definitions in `guidance/catalog.py` using `python manage.py seed_careers` (the seed command reads the checked-in JSON, it does not fetch anything from the network).

## India pathway references

The dataset links relevant official information pages for exams/regulators when the catalogue has a specific route note, including NTA JEE Main and NEET-UG, the Consortium of NLUs CLAT page, ICAI Foundation, Council of Architecture, NID, UCEED, UPSC, NMC, Indian Nursing Council, Pharmacy Council of India and Bar Council of India. These links are navigation aids, not a claim that an exam is compulsory for every role or institution. The application labels exams as relevant to some programmes and directs users to check current notices.

India role routes are brief orientation notes, not official eligibility determinations. Course recognition, admission criteria, entrance processes, licensing, professional registration and state/employer rules can change. Where there is no dependable role-specific official source in the current catalogue, the app gives a general route caveat and links to the National Career Service or O*NET rather than inventing an exam, credential or provider.

The National Dental Commission came into effect on 19 March 2026 and replaced the Dental Council of India. The official site says it is in transition; the Dentist record therefore points there and explicitly asks users to verify current notices. Source: [Ministry of Health and Family Welfare / PIB announcement](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2242888&lang=2&reg=3), [official commission site](https://dciindia.gov.in/).

## Coverage limits

This is a curated 67-role sample, not a complete O*NET export or an exhaustive India occupation registry. O*NET occupation mappings are based on the U.S. occupational taxonomy, so local job titles, informal work, regional occupations, caste/gender barriers, disability accommodations, pay, labour demand and local pathways are not represented comprehensively. Role skill tags are a compact matching vocabulary, not complete competency standards. Users should confirm real-world routes with the linked regulator, institution, state authority or employer.
