from agents.research_agent import ResearchAgent
from agents.execution_agent import ExecutionAgent

class Orchestrator:

    def __init__(self):
        self.research_agent = ResearchAgent()
        self.execution_agent = ExecutionAgent()

    def route(self, user_input):
        if "search" in user_input:
            return self.research_agent.run(user_input)

        if "execute" in user_input:
            return self.execution_agent.run(user_input)

        return self.research_agent.run(user_input)
