from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import SerperDevTool


@CrewBase
class LinkedinAgent():
    """LinkedinAgent crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    
    @agent
    def research_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['research_agent'], 
            verbose=True
        )
    

    @agent
    def message_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['message_agent'], 
            verbose=True
        )

    @agent
    def sender_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['sender_agent'], 
            verbose=True
        )

    
    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], 
        )
    
    
    @task
    def message_task(self) -> Task:
        return Task(
            config=self.tasks_config['message_task'],
        )


    @task
    def send_task(self) -> Task:
        return Task(
            config=self.tasks_config['send_task'], 
        )

    @crew
    def crew(self) -> Crew:
        """Creates the LinkedinAgent crew"""
       

        return Crew(
            agents=self.agents, 
            tasks=self.tasks, 
            process=Process.sequential,
            verbose=True,
        )
