import asyncio
from src.agents.sales_agents import sales_agent1, sales_agent2, sales_agent3
from src.agents.sales_picker_agent import sales_picker
from src.agents.sales_manager_agent import sales_manager
from src.tools.email_sender import send_email
from agents import Runner, trace
from dotenv import load_dotenv

load_dotenv()

async def main():
    sales_manager_message = "Send out a cold sales email addressed to Dear CEO from Alice"
    result = await Runner.run(sales_manager, sales_manager_message)
    print(f"Sales manager result:\n{result.final_output}")


if __name__ == "__main__":
    asyncio.run(main())