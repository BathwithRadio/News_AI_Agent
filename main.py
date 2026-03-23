import dotenv
from pydantic import config

dotenv.load_dotenv()

from crewai import Crew, Agent, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class TranslatorCrew:
    
    #this is role playing, More you tell the AI, better be perform
    @agent
    def translator_agent(self):
        return Agent(
            # AI가 더 잘 돌아가게 하고 싶다면 이 세 개에 투자를 많이 해야 한다.
            config=self.agents_config["translator_agent"]
        )


    @task
    def translate_task(self):
        return Task(
            config=self.tasks_config["translate_task"]
        )

    @task
    def retranslate_task(self):
        return Task(
            config=self.tasks_config["retranslate_task"]
        )

    @crew
    def assemble_crew(self):
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            verbose=True,
        )

TranslatorCrew().assemble_crew().kickoff(
    inputs={"sentence": "I'm Dean and I like to ride my bicicle in Napoli"}
)