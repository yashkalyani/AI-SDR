# YKs-SDR

YKs-SDR is an AI-powered sales email orchestration system designed to help you draft, select, and send top-quality cold sales emails using agent-based automation and modern AI models.

---

## Features

- **Multi-Agent Sales Email Drafting**: Uses different AI personas (professional, humorous, concise) to generate multiple cold email variants.
- **Smart Selection**: Automatically picks the best email using a customer-perspective agent.
- **Sales Manager Automation**: An agent coordinates the whole workflow from drafting to delivery, with easy handoff for sending.
- **Production-ready Sending**: Easily connect to SendGrid to deliver your selected sales email directly to recipients.
- **Modular Framework**: Add or customize agents, tools, and workflows for your needs.
- **.env-based Security**: All API and sensitive keys loaded through environment files for best practice in dev and production.

---

## Quickstart

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/YKs-SDR.git
cd YKs-SDR
```

### 2. Install dependencies

We recommend using [uv](https://github.com/astral-sh/uv) for fast Python dependency management, but `pip` also works:

```bash
uv pip install -r requirements.txt
```
…or to use the full, richer dependency set:
```bash
uv pip install . 
```

### 3. Environment Configuration

Create a `.env` file in the project root:

```
OPENAI_API_KEY=sk-...
SENDGRID_API_KEY=your-sendgrid-api-key
```

*The `.env` file is loaded automatically when you run the project.*

---

### 4. Run the Orchestration

From the project root, run:

```bash
uv run -m src.main
```
The best cold sales email will be composed, selected, and delivered to your configured recipient! Check your terminal for output and errors.

---

## Project Structure

```
src/
  agents/
    sales_agents.py         # Agent personas for cold email generation
    sales_picker_agent.py   # Agent that selects the best draft
    sales_manager_agent.py  # Automated workflow agent
    ...                     # (other agent modules)
  tools/
    email_sender.py         # Tool to send emails via SendGrid
    agent_tools.py          # Utilities for agent/tool integration
    contact_loader.py       # (future: load and manage contact lists)
  main.py                   # Main orchestration entrypoint
requirements.txt
pyproject.toml
README.md
.env.example                # (recommended: add with example values)
```

---

## Adding Your Own Agents & Tools

- **New Agent:** Add an agent to `src/agents/` and register it in your workflow or manager agent.
- **Custom Tool:** Create functions in `src/tools/`, decorate with `@function_tool`, and import where needed.
- **New Email Logic:** Adjust prompts/instructions in agent files for different email strategies.

---

## Extending and Customization

- Integrate more advanced LLM models, custom evaluation agents, or team handoff logic.
- Send to real customer lists by modifying `email_sender.py` (currently sends to demo/test addresses).
- Build a UI (Gradio and frontend support is easy to add, see `pyproject.toml` dependencies).

---

## Dependencies

Major dependencies:
- `openai`
- `sendgrid`
- `python-dotenv`
- [`autogen-agentchat`](https://github.com/microsoft/autogen) ecosystem
- See `pyproject.toml` for full details.

---

## License

MIT License. See [LICENSE](LICENSE).

---

## Maintainer

[Yash Kalyani](https://github.com/yashkalyani)

---

*PRs and suggestions welcome!*
