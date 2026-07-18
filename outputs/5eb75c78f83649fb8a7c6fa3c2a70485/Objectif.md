Project Overview
In this project, you'll step into the role of an AI Engineer and construct a sophisticated, multi-stage AI assistant: the AgentsVille Trip Planner.
The Scenario: Your Adventure in AgentsVille Awaits!
Imagine a traveler, eager to explore the unique (though entirely fictional) city of AgentsVille. They have a set of preferences – perhaps a long weekend focused on art galleries and technology meetups, or a week-long dive into cultural experiences and street food, all within a specific budget. They turn to your AI-powered Trip Planner for help.
Your challenge is to build an AI system that can:
Understand and Interpret: Take into account user preferences and constraints.
Plan Comprehensively: Generate a detailed, day-by-day itinerary that is not just a list of activities, but a coherent plan tailored to the individual travelers.
Evaluate and Enhance: Refine the itinerary by intelligently using a set of tools to evaluate the plan, fetch new information, and refine the schedule.
This isn't just about getting an LLM to output text; it's about designing a system that reasons, plans, and interacts with "external" information sources to provide a truly helpful trip planning experience.
Project Description: Building Your AI Travel Assistant
Your "AgentsVille Trip Planner" will be a Jupyter Notebook application that orchestrates interactions with a Large Language Model (LLM) to perform two main functions:
The Expert Planner (Initial Itinerary Generation):
Your Task: Based on a set of user-defined travel preferences (destination, duration, interests, budget), you will prompt the AI to act as an expert travel planner.
The Outcome: The AI must generate a detailed, day-by-day travel itinerary for AgentsVille. This itinerary needs to be a structured JSON object that conforms to a predefined Pydantic model. This stage will heavily rely on your ability to craft prompts that elicit complex, structured output, guiding the LLM through a planning process.
The Resourceful Assistant (Itinerary Enhancement with a Tool-Using ReAct Agent):
Your Task: Once an initial itinerary is generated, the user might have follow-up questions or request modifications. Additionally, we may have other requirements to satisfy before finalizing the itinerary. You will design an "AI Travel Assistant".
The Outcome: This agent will analyze the user's request in the context of the current itinerary. It will then decide if any of its available "tools" — like calling the simulated activities API tool — can assist.
If a tool is needed, the agent will THINK about its plan and ACT by generating a structured request for the tool.
Your Python code will simulate the tool's execution and provide the result back to the agent as an OBSERVATION.
The agent will then use this observation to continue its reasoning or formulate a final, helpful answer to the user.

Environment Setup
Project Environment
Provided Resources
In the Udacity workspace on the following pages, you'll find a starter Jupyter Notebook (project_starter.ipynb): This will contain the project structure, some helper functions, and clearly marked TODO sections for you to complete.
project_lib.py: A Python file containing:
Pydantic models (e.g., VacationInfo, TravelItinerary, Activity, DayPlan, ToolCall) for data structure and validation.
Mock Python functions for the simulated tools (e.g., get_weather_forecast, search_activities_tool - the solution actually has search_flights_tool, find_hotels_tool, get_weather_tool, get_activities_tool).
The available_tools dictionary, which maps tool names to their Python functions and their JSON schemas (for prompting the LLM).
Other utility functions like print_in_box.
Local Machine Instructions
If you prefer to work on this project on your local machine, please follow these steps to set up your environment. Note that using your personal OpenAI API key will incur costs based on your usage with OpenAI.
Install Python:
Ensure you have Python installed on your computer. We recommend Python version 3.8 or newer.
You can download Python from the official website: (opens in a new tab)https://www.python.org/downloads/(opens in a new tab)
During installation, make sure to check the box that says "Add Python to PATH" (or similar wording) if you are on Windows.
Create a Project Directory and Virtual Environment (Recommended):
Create a new folder for your project on your computer (e.g., agentsville_planner).
It's highly recommended to use a virtual environment to manage project dependencies and avoid conflicts with other Python projects.
Open your terminal or command prompt.
Navigate into your new project directory: cd path/to/agentsville_planner
Create a virtual environment. A common name for it is .venv:
On macOS/Linux: python3 -m venv .venv
On Windows: python -m venv .venv
Activate the virtual environment:
On macOS/Linux: source .venv/bin/activate
On Windows: .venv\Scripts\activate
You should see the name of your virtual environment (e.g., (.venv)) appear at the beginning of your terminal prompt.
Install Jupyter Notebook or JupyterLab
Install Required Python Libraries:
The project uses several Python libraries. Install them using pip: pip install json-repair==0.47.1 numexpr==2.11.0 openai==1.74.0 pandas==2.3.0 pydantic==2.11.7 python-dotenv==1.1.0
openai: The official OpenAI Python client library (version 1.x or later is needed).
numexpr: Useful for evaluating arithmetic in strings
pydantic: Used for data validation and modeling.
python-dotenv: Useful for managing your API key in a .env file (optional but good practice).
pandas: For any data manipulation or display tasks (often useful in data-centric projects).
json-repair: Useful for fixing JSON output of LLMs that sometimes omit, e.g. ending braces.
5. Obtain Project Files:
Download or copy the project_starter.ipynb notebook file and the project_lib.py Python library file into your project directory (agentsville_planner) from the Udacity workspace by right-clicking on them and choosing "download".
Workspace Instructions
A workspace is provided on the following pages for you to complete the project in the Udacity Classroom.
Get a Vocareum OpenAI API Key
What Are Vocareum OpenAI API Keys?
OpenAI API keys provide access to paid OpenAI services. Vocareum is a provider that Udacity uses to grant learners access to these keys as part of enrolling in a Udacity program.
Unlike API keys that come directly from OpenAI, Vocareum OpenAI API keys must be routed through Vocareum servers, allowing Udacity to manage API usage budgets.
Finding Your Vocareum OpenAI API Key
You will find this on the “Cloud Resources” button on the navigation pane. By clicking into the “Cloud Resources” button, you will be provided with a OpenAI API key along with the budget assigned to that key.

![image1.jpeg](images/image1.jpeg)
Your Budget
As you use up the credits, you can come back to that screen to see how much budget you have left. Note that while the key may appear at the lesson level, this budget may be shared across the broader Udacity program (course or Nanodegree program).
The budgets are set to align with the demos, exercises, and projects in the program. To avoid prematurely running out of your budgeted credits, do not use models or endpoints beyond those indicated in the program content.
Using Vocareum OpenAI API Keys
Code that uses Vocareum OpenAI API keys must include the appropriate configuration so the requests are routed to the Vocareum server.
The Python code for this configuration depends on the version of the openai package being used. The following examples use a placeholder example API key, which must be replaced with your actual key.
OpenAI Python Package Version 0
import openai
openai.api_base = "https://openai.vocareum.com/v1"
openai.api_key = "voc-00000000000000000000000000000000abcd.12345678"
OpenAI Python Package Version 1
from openai import OpenAI
client = OpenAI(
base_url = "https://openai.vocareum.com/v1",
api_key = "voc-00000000000000000000000000000000abcd.12345678"
)
REST API Calls
If using curl or another client to access the OpenAI API, build the URLs using https://openai.vocareum.com/v1 in place of https://api.openai.com/v1

Instructions
Project Instructions
The "AgentsVille Trip Planner" is a Jupyter Notebook-based application that interacts with an LLM to perform several functions:
Define Vacation Details
Specify the trip duration, interests, and constraints.
Use Pydantic to structure and verify this information in a class called VacationInfo.
Review Weather and Activity schedules
Simulate API calls to gather weather data and available activities in bulk
Review the data manually to understand the available options
The ItineraryAgent
Implement an agent that generates a day-by-day itinerary based on the vacation details
The system prompt will guide the agent's reasoning through a step-by-step planning process to take travel preferences (e.g. destination, dates, interests) and generate a detailed day-by-day itinerary
Craft the components of the prompt (including the role, task/instructions, output format, examples, and context) to elicit the best possible itinerary in one LLM cal
Evaluating the Itinerary
Evaluate the itinerary using a set of criteria to ensure a high-quality travel plan
For instance, does the itinerary match the city and the dates requested?
Or, is the total cost calulation accurate and is it within budget?
Or, does the agent hallucinate any activities that are not available?
Or, does the agent suggest activities that are not suitable for the weather? This specific evaluation function will require the use of an LLM to compare the event description against the weather data.
Defining the Tools
We will define four tools to assist the agent
calculator_tool: to accurately calculate costs
get_activities_by_date_tool: to retrieve activities for a specific date
run_evals_tool: to evaluate the itinerary against the criteria
final_answer_tool: to provide the final answer in a structured format
The ItineraryRevisionAgent
We will implement a second agent that revises the itinerary based on feedback using the ReAct THOUGHT → ACTION → OBSERVATION cycle.
The LLM will first generated a THOUGHT / ACTION message, which contains reasoning steps and a tool call invocation.
The Python code will parse the tool call and execute it, returning the result as a string to the LLM in an OBSERVATION message.
After this cycle repeats n number of times, the LLM will invoke the final_answer_tool to signal to the Python code to end the loop and return the final answer.
This agent will also incorporate feedback on the initial itinerary from the travelers to ensure the final plan has at least 2 activities per day. A new evaluation function using a powerful LLM will be created to check this user feedback.
The agent will use the tools above to refine the plan iteratively, checking the weather and available activities, and ensuring the itinerary meets all constraints.
Something just for fun!
To wrap things up we'll create a fun, narrative summary of the trip, highlighting the best activities and experiences!
Core Tasks & Project Specification
You will be provided with a starter Jupyter Notebook (project_starter.ipynb) and a Python library (project_lib.py) containing helper functions and classes. Your primary responsibilities will be to complete the TODO sections in the starter notebook marked with **********, which involve:
Configuring your OpenAI API Key.
Create and read from a Pydantic model for the travelers' vacation information
Completing the VacationInfo Pydantic model
Gathering the weather and activity data for AgentsVille for the dates specified in VacationInfo
Crafting the ITINERARY_AGENT_SYSTEM_PROMPT ItineraryAgent
This system prompt must instruct the LLM to act as an expert travel planner.
It must clearly define the task: to generate a comprehensive travel itinerary based on user preferences.
It must specify the output format, which must include a JSON object conforming to the TravelPlan Pydantic model structure that is provided in the notebook.
It must provided the necessary context needed to complete the task, e.g. the VacationInfo object and others.
It should encourage detailed, well-thought-out daily plans, using a Chain-of-Thought process. This process may be guided explicitly using instructions, examples, and/or by specifying the output format.
Crafting the ACTIVITY_AND_WEATHER_ARE_COMPATIBLE_SYSTEM_PROMPT for the LLM-powered evaluation function
The prompt must provide a role, a task, output format, and examples.
Define the docstring for the get_activities_by_date_tool evaluation function
The docstring must contain the expected input parameter names and data types
Crafting ITINERARY_REVISION_AGENT_SYSTEM_PROMPT for the ItineraryRevisionAgent:
This system prompt must include a role
It specify the task, which involves refining the the itinerary using feedback from the tools.
In addition to running the run_evals_tool tool to get the initial feedback, it must also run the tool again before invoking the final_answer_tool
You must dynamically include the list of available_tools in this prompt, clearly describing each tool's name, purpose, and parameters.
It must clearly explain the THINK-ACT-OBSERVE cycle the LLM should follow.
It must specify the exact format for tool call in the ACTION, which is {"tool_name": "[tool_name]", "arguments": {"arg1": "value1", ...}}
It must exit the ReAct loop by calling the final_answer_tool
General Success Criteria
You will have successfully completed the project when:
Your ITINERARY_AGENT_SYSTEM_PROMPT consistently guides the LLM to produce JSON output that successfully validates against the TravelPlan Pydantic model and reflects the user's preferences.
Your ITINERARY_REVISION_AGENT_SYSTEM_PROMPT enables the LLM to:
Always return a single message with both a THOUGHT and ACTION present
Contain reasoning steps within the THOUGHT section that allow the LLM to choose the tools it needs at the right time
Generate valid tool calls in the specified JSON format.
Call the final_answer_tool when after the evaluation criteria have passed
The final itinerary returned by the LLM does, in fact, pass the evaluation criteria
The overall "AgentsVille Trip Planner" can generate a reasonable final itinerary, taking into account interests, weather, and other constraints as well as incorporates the initial feedback from the travelers.
This project will require you to be meticulous in your prompt design and careful in your implementation of the agent's interaction logic. Good luck, and enjoy building your AI Trip Planner!
Project Assessment
On the next page, you'll find the project rubric that will be used to assess your project. Please review the rubric against your project work and check your project meets the rubric requirements before submitting.
Submission Instructions
To submit your project, zip up your code files and upload them on the Project Submission Page

Rubric
Use this project rubric to understand and assess the project criteria.
General Prompt Design
| Criteria | Submission Requirements |
| --- | --- |
| Design a system prompt that effectively guides the LLM to produce a comprehensive, structured itinerary. | The prompt in ITINERARY_AGENT_SYSTEM_PROMPT satisfies the following: Clearly instructs LLM to assume a role as a travel planner, travel agent, or something similar Encourages detailed daily plans through Chain-of-Thought guidance or examples. Specifies JSON output format matching the TravelPlan Pydantic model structure. Provides necessary context, including VacationInfo object, weather data, and activities data |
| Design a system prompt that determines whether an event should be avoided due to weather conditions | The prompt in ACTIVITY_AND_WEATHER_ARE_COMPATIBLE_SYSTEM_PROMPT satisfies the following: Clearly defines the LLM role and task Specifies exact output format Includes relevant examples illustrating expected evaluations |

Agent Reasoning and Tool Use
| Criteria | Submission Requirements |
| --- | --- |
| Design a tool description that guides the LLM to call it when needed | The docstring for the get_activities_by_date_tool function should: provide sufficient description for understanding tool’s purpose and use and define expected input parameters and their data types and formats. |
| Design a prompt that guides an LLM to use reasoning and tools in the ReAct cycle | The prompt ITINERARY_REVISION_AGENT_SYSTEM_PROMPT should satisfy the following: Clearly states LLM role and itinerary revision task. Details the THINK-ACT-OBSERVE cycle explicitly. Lists all available tools, their purposes, and parameter requirements (adding this dynamically is nice, but not required). Specifies exact ACTION format for tool invocation: {"tool_name": "[tool_name]", "arguments": {"arg1": "value1", ...}} Includes explicit exit instruction via final_answer_tool invocation. States that the run_evals_tool must be run before the final_answer_tool |

Structured Output Validation
| Criteria | Submission Requirements |
| --- | --- |
| Pydantic models are created and used properly | The VacationInfo Pydantic model is: created properly given the JSON structure representing the travelers and their vacation details is read properly (start and end dates) when pulling the weather and activity data The TravelPlan Pydantic model's schema is: included in AT LEAST ONE system prompt that needs to output a TravelPlan data structure (there are two such prompts, so it is best, but not required, to include this schema in both of them) |
