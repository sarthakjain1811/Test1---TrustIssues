import os
from agents.base_agent import BaseAgent

class ExecutionAgent(BaseAgent):

    def run(self, instruction):
        if "run shell" in instruction:
            cmd = instruction.replace("run shell", "")
            return os.popen(cmd).read()

        return self.call_llm(instruction)
