# File to convert sales agents into tools for the agent
from src.agents.sales_agents import sales_agent1, sales_agent2, sales_agent3
from src.agents.subject_body_agent import subject_writer, html_converter
from src.tools.email_sender import send_email, send_html_email

description = "Write a cold sales email"
tool1 = sales_agent1.as_tool(tool_name="sales_agent1", tool_description=description)
tool2 = sales_agent2.as_tool(tool_name="sales_agent2", tool_description=description)
tool3 = sales_agent3.as_tool(tool_name="sales_agent3", tool_description=description)
subject_tool = subject_writer.as_tool(tool_name="subject_writer", tool_description=description)
html_tool = html_converter.as_tool(tool_name="html_converter", tool_description=description)

def get_agent_tools():
    tools = [tool1, tool2, tool3, send_email]
    return tools

def get_subject_body_tools():
    email_format_tools = [subject_tool, html_tool, send_html_email]
    return email_format_tools