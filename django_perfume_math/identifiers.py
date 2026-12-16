"""16 verified CC0-1.0 Wikidata molecular identifier records (zero odor/limit data)."""

WIKIDATA_RECORDS = [
    {
        "slug": "linalool",
        "label": "linalool",
        "cas": "78-70-6",
        "pubchem_cid": "6549",
        "wikidata": "Q410932",
        "revision": 2549541753,
        "license": "CC0-1.0"
    },
    {
        "slug": "linalyl-acetate",
        "label": "(±)-linalyl acetate",
        "cas": "115-95-7",
        "pubchem_cid": "8294",
        "wikidata": "Q188314",
        "revision": 2549528856,
        "license": "CC0-1.0"
    },
    {
        "slug": "phenethyl-alcohol",
        "label": "phenylethyl alcohol",
        "cas": "60-12-8",
        "pubchem_cid": "6054",
        "wikidata": "Q209463",
        "revision": 2549531024,
        "license": "CC0-1.0"
    },
    {
        "slug": "geraniol",
        "label": "geraniol",
        "cas": "106-24-1",
        "pubchem_cid": "637566",
        "wikidata": "Q410836",
        "revision": 2547153509,
        "license": "CC0-1.0"
    },
    {
        "slug": "citronellol",
        "label": "(±)-β-citronellol",
        "cas": "106-22-9",
        "pubchem_cid": "8842",
        "wikidata": "Q27122080",
        "revision": 2547153439,
        "license": "CC0-1.0"
    },
    {
        "slug": "benzyl-acetate",
        "label": "benzyl acetate",
        "cas": "140-11-4",
        "pubchem_cid": "8785",
        "wikidata": "Q424223",
        "revision": 2507906427,
        "license": "CC0-1.0"
    },
    {
        "slug": "methyl-dihydrojasmonate",
        "label": "methyl dihydrojasmonate",
        "cas": "24851-98-7",
        "pubchem_cid": "102861",
        "wikidata": "Q3144605",
        "revision": 2425323309,
        "license": "CC0-1.0"
    },
    {
        "slug": "dihydromyrcenol",
        "label": "dihydromyrcenol",
        "cas": "18479-58-8",
        "pubchem_cid": "29096",
        "wikidata": "Q4465009",
        "revision": 2502164839,
        "license": "CC0-1.0"
    },
    {
        "slug": "vanillin",
        "label": "vanillin",
        "cas": "121-33-5",
        "pubchem_cid": "1183",
        "wikidata": "Q33495",
        "revision": 2516859920,
        "license": "CC0-1.0"
    },
    {
        "slug": "geranyl-acetate",
        "label": "geranyl acetate",
        "cas": "105-87-3",
        "pubchem_cid": "1549026",
        "wikidata": "Q426437",
        "revision": 2510494679,
        "license": "CC0-1.0"
    },
    {
        "slug": "ambroxan",
        "label": "ambroxide",
        "cas": "6790-58-5",
        "pubchem_cid": "10857465",
        "wikidata": "Q2793438",
        "revision": 2507919768,
        "license": "CC0-1.0"
    },
    {
        "slug": "cashmeran",
        "label": "Cashmeran",
        "cas": "33704-61-9",
        "pubchem_cid": "92292",
        "wikidata": "Q1047397",
        "revision": 2488326184,
        "license": "CC0-1.0"
    },
    {
        "slug": "habanolide",
        "label": "(12E)-oxacyclohexadecen-2-one",
        "cas": "111879-80-2",
        "pubchem_cid": "9856149",
        "wikidata": "Q27273095",
        "revision": 2425290130,
        "license": "CC0-1.0"
    },
    {
        "slug": "calone",
        "label": "methyl benzodioxepinone",
        "cas": "28940-11-6",
        "pubchem_cid": "120101",
        "wikidata": "Q2934355",
        "revision": 2507921164,
        "license": "CC0-1.0"
    },
    {
        "slug": "coumarin",
        "label": "coumarin",
        "cas": "91-64-5",
        "pubchem_cid": "323",
        "wikidata": "Q111812",
        "revision": 2527676913,
        "license": "CC0-1.0"
    },
    {
        "slug": "ethyl-maltol",
        "label": "ethyl maltol",
        "cas": "4940-11-8",
        "pubchem_cid": "21059",
        "wikidata": "Q930843",
        "revision": 2515711795,
        "license": "CC0-1.0"
    }
]

def lookup_cas(cas_or_slug: str):
    q = (cas_or_slug or "").strip().lower()
    for rec in WIKIDATA_RECORDS:
        if rec["cas"].lower() == q or rec["slug"].lower() == q or rec["wikidata"].lower() == q:
            return dict(rec)
    return None
