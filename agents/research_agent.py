from agents.base_agent import BaseAgent
from memory.vector_store import store_memory, search_memory

class ResearchAgent(BaseAgent):

    def run(self, query):
        store_memory(query)
        past_context = search_memory(query)

        prompt = f"""
        Use the following context to answer:
        {past_context}

        Question: {query}
        """

        return self.call_llm(prompt)
