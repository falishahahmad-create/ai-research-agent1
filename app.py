from ddgs import DDGS

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


# Define the input schema
class SearchInput(BaseModel):

    query: str = Field(
        description="The search query to find relevant information on the internet."
    )


# Create the search tool
class DuckDuckGoSearchTool(BaseTool):

    name: str = "DuckDuckGo Search"

    description: str = (
        "Search the internet using DuckDuckGo. "
        "Use this tool to find relevant information, "
        "facts, research, and recent developments."
    )

    args_schema: type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:

        try:

            results = []

            with DDGS() as ddgs:

                search_results = ddgs.text(
                    query,
                    max_results=6
                )

                for result in search_results:

                    title = result.get("title", "No title")

                    body = result.get("body", "No description")

                    link = result.get("href", "")

                    results.append(
                        f"""
                        Title: {title}

                        Description: {body}

                        Source: {link}
                        """
                    )

            if not results:

                return "No search results found."

            return "\n\n".join(results)

        except Exception as e:

            return f"Search error: {str(e)}"
