import uuid

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from types import SimpleNamespace


class AzureAISearchVectorStore:
    """Azure AI Search vector store."""

    def __init__(
        self,
        endpoint: str,
        api_key: str,
        index_name: str
    ) -> None:
        self.client = SearchClient(
            endpoint=endpoint,
            index_name=index_name,
            credential=AzureKeyCredential(api_key)
        )

    def upload_chunks(
        self,
        chunks,
        embeddings,
        company: str,
        year: str,
        source_file: str
    ) -> None:

        documents = []

        for chunk in chunks:
            vector = embeddings.embed_query(
                chunk.page_content
            )

            documents.append({
                "id": str(uuid.uuid4()),
                "company": company,
                "year": year,
                "source_file": source_file,
                "content": chunk.page_content,
                "content_vector": vector
            })

        result = self.client.upload_documents(documents)

        uploaded = sum(
            item.succeeded for item in result
        )

        print(
            f"Uploaded {uploaded}/{len(documents)} chunks."
        )


class Retriever:
    """Retrieve document content and source metadata."""

    def __init__(self, client):
        self.client = client

    def invoke(
        self,
        query: str,
        company: str | None = None,
        year: int | None = None,
        top_k: int = 20
    ) -> list:

        filters = []

        if company:
            safe_company = company.replace("'", "''")
            filters.append(
                f"company eq '{safe_company}'"
            )

        if year is not None:
            filters.append(
                f"year eq '{year}'"
            )

        filter_expr = (
            " and ".join(filters)
            if filters else None
        )

        search_params = {
            "search_text": query,
            "top": top_k,
            "select": [
                "id",
                "company",
                "year",
                "source_file",
                "content"
            ]
        }

        if filter_expr:
            search_params["filter"] = filter_expr

        results = self.client.search(**search_params)

        documents = []

        for result in results:

            content = result.get("content", "")

            if not content or not content.strip():
                continue

            metadata = {
                "id": result.get("id"),
                "company": result.get("company"),
                "year": result.get("year"),
                "source_file": result.get("source_file"),
                "search_score": result.get("@search.score")
            }

            documents.append(
                SimpleNamespace(
                    page_content=content,
                    metadata=metadata
                )
            )

        return documents