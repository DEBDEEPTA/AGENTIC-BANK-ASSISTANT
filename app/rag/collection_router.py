class CollectionRouter:

    COLLECTION_MAPPING = {
        "branch": ["branches","kotak_bank_faq"],
        "atm": ["atm_locations","kotak_bank_faq"],

        "kyc": ["kotak_bank_faq"],
        "faq": ["kotak_bank_faq"],
        "policy": ["kotak_bank_faq"],

    }

    DEFAULT_COLLECTIONS = [
        "kotak_bank_faq",
        "branches",
    ]

    @classmethod
    def get_collections(cls,query: str):

        query = query.lower()
        collections = []
        for keyword, targets in (cls.COLLECTION_MAPPING.items()):

            if keyword in query:
                collections.extend(targets)

        if not collections:
            return cls.DEFAULT_COLLECTIONS

        return list(set(collections))