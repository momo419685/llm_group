# Simplified Trading Agents Graph
#
# This module sets up the LangGraph workflow for the simplified trading agents system.
# The graph coordinates the flow between analysts, debaters, and supervisor.
#
# Workflow:
# 1. Market Analyst (technical analysis)
# 2. Fundamental Analyst (financial analysis)
# 3. Bull Debater (bullish case)
# 4. Bear Debater (bearish case)
# 5. Supervisor (final risk-tiered recommendations)

from typing import Dict, Any
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

from state import TradingState
from config import (
    LLM_PROVIDER,
    LLM_MODEL,
    LLM_TEMPERATURE,
    SUPERVISOR_MODEL,
    SUPERVISOR_TEMPERATURE,
    GOOGLE_GENAI_API_KEY,
    OPENAI_API_KEY,
    ANTHROPIC_API_KEY,
    DEEPSEEK_API_KEY,
    DEEPSEEK_BASE_URL,
    MARKET_ANALYST_MODEL,
    FUNDAMENTALS_ANALYST_MODEL,
    BULL_DEBATER_MODEL,
    BEAR_DEBATER_MODEL,
    MARKET_ANALYST_TEMPERATURE,
    FUNDAMENTALS_ANALYST_TEMPERATURE,
    BULL_DEBATER_TEMPERATURE,
    BEAR_DEBATER_TEMPERATURE
)

# Import agent factories
from agent.market_analyst_v2 import create_market_analyst
from agent.fundamentals_analyst_v2 import create_fundamentals_analyst
from agent.news_analyst_v2 import create_news_analyst
from agent.bull_debater_v2 import create_bull_debater
from agent.bear_debater_v2 import create_bear_debater
from agent.supervisor_v2 import create_supervisor


def create_llm(provider: str, model: str, temperature: float, api_key: str, base_url: str = None):
    """
    Factory function to create LLM instances based on provider.
    
    Args:
        provider: LLM provider ("google", "openai", "anthropic", "deepseek")
        model: Model name
        temperature: Temperature setting
        api_key: API key for the provider
        base_url: Base URL for the API (used for DeepSeek)
        
    Returns:
        Configured LLM instance
    """
    if provider.lower() == "google":
        return ChatGoogleGenerativeAI(
            model=model,
            temperature=temperature,
            google_api_key=api_key
        )
    elif provider.lower() == "openai":
        return ChatOpenAI(
            model=model,
            temperature=temperature,
            openai_api_key=api_key
        )
    elif provider.lower() == "anthropic":
        return ChatAnthropic(
            model=model,
            temperature=temperature,
            anthropic_api_key=api_key
        )
    elif provider.lower() == "deepseek":
        # DeepSeek uses OpenAI-compatible API
        return ChatOpenAI(
            model=model,
            temperature=temperature,
            openai_api_key=api_key,
            openai_api_base=base_url
        )
    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")


class TradingAgentsGraph:
    """
    Main graph coordinator for simplified trading agents system.

    Sets up a linear workflow:
    START → Market Analyst → Fundamental Analyst → News Analyst → Bull Debater → Bear Debater → Supervisor → END

    Each agent:
    - Reads from shared state
    - Performs its specialized analysis
    - Writes results back to state
    - Passes control to next agent
    """

    def __init__(
        self,
        llm_model: str = None,
        llm_temperature: float = None,
        debug: bool = False
    ):
        """
        Initialize the trading agents graph.

        Args:
            llm_model: LLM model name (defaults to config.LLM_MODEL)
            llm_temperature: LLM temperature (defaults to config.LLM_TEMPERATURE)
            debug: Whether to enable debug mode with detailed logging
        """
        self.debug = debug

        # Initialize LLMs - separate models for analysts/debaters vs supervisor
        model_name = llm_model or LLM_MODEL
        temperature = llm_temperature if llm_temperature is not None else LLM_TEMPERATURE

        # Get API key and base URL based on provider
        if LLM_PROVIDER.lower() == "google":
            api_key = GOOGLE_GENAI_API_KEY
            base_url = None
        elif LLM_PROVIDER.lower() == "openai":
            api_key = OPENAI_API_KEY
            base_url = None
        elif LLM_PROVIDER.lower() == "anthropic":
            api_key = ANTHROPIC_API_KEY
            base_url = None
        elif LLM_PROVIDER.lower() == "deepseek":
            api_key = DEEPSEEK_API_KEY
            base_url = DEEPSEEK_BASE_URL
        else:
            raise ValueError(f"Unsupported LLM provider: {LLM_PROVIDER}")

        # Create LLM instances for each agent
        self.market_analyst_llm = create_llm(
            provider=LLM_PROVIDER,
            model=MARKET_ANALYST_MODEL,
            temperature=MARKET_ANALYST_TEMPERATURE,
            api_key=api_key,
            base_url=base_url
        )

        self.fundamentals_analyst_llm = create_llm(
            provider=LLM_PROVIDER,
            model=FUNDAMENTALS_ANALYST_MODEL,
            temperature=FUNDAMENTALS_ANALYST_TEMPERATURE,
            api_key=api_key,
            base_url=base_url
        )

        self.bull_debater_llm = create_llm(
            provider=LLM_PROVIDER,
            model=BULL_DEBATER_MODEL,
            temperature=BULL_DEBATER_TEMPERATURE,
            api_key=api_key,
            base_url=base_url
        )

        self.bear_debater_llm = create_llm(
            provider=LLM_PROVIDER,
            model=BEAR_DEBATER_MODEL,
            temperature=BEAR_DEBATER_TEMPERATURE,
            api_key=api_key,
            base_url=base_url
        )

        self.supervisor_llm = create_llm(
            provider=LLM_PROVIDER,
            model=SUPERVISOR_MODEL,
            temperature=SUPERVISOR_TEMPERATURE,
            api_key=api_key,
            base_url=base_url
        )

        # Backward compatibility - keep self.llm for any legacy usage
        self.llm = self.market_analyst_llm

        if self.debug:
            print(f"[TradingAgentsGraph] Initialized with agent-specific models:")
            print(f"  - Market Analyst: {MARKET_ANALYST_MODEL}, temperature: {MARKET_ANALYST_TEMPERATURE}")
            print(f"  - Fundamentals Analyst: {FUNDAMENTALS_ANALYST_MODEL}, temperature: {FUNDAMENTALS_ANALYST_TEMPERATURE}")
            print(f"  - Bull Debater: {BULL_DEBATER_MODEL}, temperature: {BULL_DEBATER_TEMPERATURE}")
            print(f"  - Bear Debater: {BEAR_DEBATER_MODEL}, temperature: {BEAR_DEBATER_TEMPERATURE}")
            print(f"  - Supervisor: {SUPERVISOR_MODEL}, temperature: {SUPERVISOR_TEMPERATURE}")

        # Build the graph
        self.graph = self._build_graph()

    def _build_graph(self):
        """
        Build the LangGraph workflow.

        Graph structure:

        START
          ↓
        market_analyst (technical analysis)
          ↓
        fundamentals_analyst (financial analysis)
          ↓
        news_analyst(news analysis)
          ↓
        bull_debater (bullish case)
          ↓
        bear_debater (bearish case)
          ↓
        supervisor (final recommendations)
          ↓
        END

        Returns:
            Compiled StateGraph ready for execution
        """
        # Create the graph
        workflow = StateGraph(TradingState)

        # Create agent nodes using factory functions with dedicated LLMs
        market_analyst_node = create_market_analyst(self.market_analyst_llm)
        fundamentals_analyst_node = create_fundamentals_analyst(self.fundamentals_analyst_llm)
        news_analyst_node = create_news_analyst(self.market_analyst_llm)  # Use market analyst LLM for news
        bull_debater_node = create_bull_debater(self.bull_debater_llm)
        bear_debater_node = create_bear_debater(self.bear_debater_llm)
        supervisor_node = create_supervisor(self.supervisor_llm)  # Use deep thinking model

        # Add nodes to the graph
        workflow.add_node("market_analyst", market_analyst_node)
        workflow.add_node("fundamentals_analyst", fundamentals_analyst_node)
        workflow.add_node("news_analyst", news_analyst_node)
        workflow.add_node("bull_debater", bull_debater_node)
        workflow.add_node("bear_debater", bear_debater_node)
        workflow.add_node("supervisor", supervisor_node)

        # Define the linear workflow edges
        workflow.set_entry_point("market_analyst")
        workflow.add_edge("market_analyst", "fundamentals_analyst")
        workflow.add_edge("fundamentals_analyst","news_analyst")
        workflow.add_edge("news_analyst","bull_debater")
        workflow.add_edge("bull_debater", "bear_debater")
        workflow.add_edge("bear_debater", "supervisor")
        workflow.add_edge("supervisor", END)

        # Compile and return
        compiled_graph = workflow.compile()

        if self.debug:
            print("[TradingAgentsGraph] Graph compiled successfully")
            print("Workflow: market_analyst → fundamentals_analyst → news_analyst → bull_debater → bear_debater → supervisor")

        return compiled_graph

    def analyze(self, ticker: str, date: str) -> Dict[str, Any]:
        """
        Run the complete trading analysis for a given ticker and date.

        This executes the full agent workflow:
        1. Fetches technical data and analyzes market conditions
        2. Fetches fundamental data and analyzes financial health
        3. Fetches news data and analyzes its impact on stock price
        4. Builds bullish case from both analyses
        5. Builds bearish case from both analyses
        6. Synthesizes all perspectives into risk-tiered recommendations

        Args:
            ticker: Stock ticker symbol (e.g., "AAPL", "MSFT")
            date: Analysis date in YYYY-MM-DD format

        Returns:
            Dictionary containing the final state with all analysis results:
            - market_analysis: Technical analysis JSON
            - fundamental_analysis: Fundamental analysis JSON
            - news_analysis: News analysis JSON
            - bull_argument: Bullish case JSON
            - bear_argument: Bearish case JSON
            - decision: Final consensus direction (from supervisor)
            - rationale: Executive summary (from supervisor)
            - confidence: Overall confidence score (from supervisor)

        Example:
            >>> graph = TradingAgentsGraph()
            >>> result = graph.analyze("AAPL", "2024-01-15")
            >>> print(result['decision'])  # 'buy', 'sell', or 'hold'
            >>> print(result['rationale'])  # Executive summary
        """
        if self.debug:
            print(f"\n[TradingAgentsGraph] Starting analysis for {ticker} on {date}")

        # Create initial state
        initial_state = {
            "ticker": ticker,
            "date": date,
            "messages": [],
            "market_analysis": "",
            "fundamental_analysis": "",
            "news_analysis": "",
            "bull_argument": "",
            "bear_argument": "",
            "decision": "neutral",
            "rationale": "",
            "confidence": 0.0,
            "supervisor_decision": ""
        }

        # Execute the graph
        if self.debug:
            # Debug mode: stream and print each step
            print("\n" + "="*80)
            print("STARTING WORKFLOW EXECUTION")
            print("="*80 + "\n")

            final_state = None
            for step_num, output in enumerate(self.graph.stream(initial_state), 1):
                node_name = list(output.keys())[0]
                print(f"\n--- Step {step_num}: {node_name.upper()} ---")

                if "messages" in output[node_name] and output[node_name]["messages"]:
                    last_message = output[node_name]["messages"][-1]
                    print(f"Message type: {type(last_message).__name__}")
                    if hasattr(last_message, 'content'):
                        content_preview = last_message.content[:200] + "..." if len(last_message.content) > 200 else last_message.content
                        print(f"Content preview: {content_preview}")

                final_state = output[node_name]

            print("\n" + "="*80)
            print("WORKFLOW EXECUTION COMPLETED")
            print("="*80 + "\n")

        else:
            # Standard mode: just invoke and get final result
            final_state = self.graph.invoke(initial_state)

        if self.debug:
            print(f"[TradingAgentsGraph] Analysis complete")
            print(f"  - Decision: {final_state.get('decision', 'N/A')}")
            print(f"  - Confidence: {final_state.get('confidence', 0.0):.2f}")
            print(f"  - Rationale: {final_state.get('rationale', 'N/A')[:100]}...")

        return final_state
    

    def get_graph_visualization(self) -> str:
        """
        Get a text representation of the graph structure.

        Returns:
            String describing the workflow
        """
        visualization = """
Trading Agents Workflow:
START → Market Analyst → Fundamental Analyst → News Analyst → Bull Debater → Bear Debater → Supervisor → END

State Flow:
- ticker, date → market_analysis → fundamental_analysis → news_analysis →
  bull_argument → bear_argument → decision, rationale, confidence
"""
        return visualization

    



# Convenience function for quick usage
def create_trading_graph(debug: bool = False) -> TradingAgentsGraph:
    """
    Factory function to create a TradingAgentsGraph instance.

    Args:
        debug: Whether to enable debug mode

    Returns:
        Configured TradingAgentsGraph ready for analysis

    Example:
        >>> graph = create_trading_graph(debug=True)
        >>> result = graph.analyze("AAPL", "2024-01-15")
    """
    return TradingAgentsGraph(debug=debug)