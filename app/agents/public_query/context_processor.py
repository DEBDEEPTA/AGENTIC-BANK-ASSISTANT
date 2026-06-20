import json

class ContextProcessor:

    @staticmethod
    def process_context(retrieved_documents: list[str]) -> str:

        formatted_documents = []
        for document in retrieved_documents:
            try:
                record = json.loads(document)
                formatted_document = "\n".join([f"{key}: {value}"for key, value in record.items()])
                formatted_documents.append(formatted_document)

            except Exception:
                formatted_documents.append(str(document))

        return "\n\n--------------------\n\n".join(formatted_documents)