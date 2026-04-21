from openai import OpenAI
from app.services.vector_store import vector_store
from app.core.config import settings

client = OpenAI(api_key=settings.openai_api_key)

class SearchService:
    def search(self, query: str):
        results = vector_store.search(query)

        formatted_results = []
        context = []

        for doc, score in results:
            user_id = doc.metadata["user_id"]

            formatted_results.append({
                "id": user_id,
                "score": float(score)
            })

            context.append(doc.page_content)

        prompt = f"""
        Ты помощник.
        Найди пользователей по запросу.

        Контекст:
        {chr(10).join(context)}

        Запрос:

        {query}

        Ответ:
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role":"user","content": prompt}]
        )

        answer = response.choices[0].message.content

        return {
            "results": formatted_results,
            "answer": answer
        }

search_service = SearchService()