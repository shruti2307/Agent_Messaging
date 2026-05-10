#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from linkedin_agent.crew import LinkedinAgent

from dotenv import load_dotenv
load_dotenv()

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        "niche": "Fintech",
        "location": "India",
        "num_leads": 10,
        "sender_name": "Shruti",
        "sender_role": "Java Backend Developer",
        "sender_context": "Working on cross-border payment systems",
        "current_year": str(datetime.now().year)
    }

    try:
        result = LinkedinAgent().crew().kickoff(inputs=inputs)
        print("\nFinal Result:\n", result)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


if __name__ == "__main__":
    run()

