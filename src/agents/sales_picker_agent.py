from agents import Agent

instructions_sales_picker = (
    "You pick the best cold sales email from the given options. \
Imagine you are a customer and pick the one you are most likely to respond to. \
Do not give an explanation; reply with the selected email only."
)

sales_picker = Agent(
    name="sales_picker",
    instructions=instructions_sales_picker,
    model="gpt-4o-mini"
)