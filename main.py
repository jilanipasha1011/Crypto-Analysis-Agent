import argparse
from dotenv import load_dotenv

load_dotenv()

from workflow import graph

def run_analysis(coin: str):
    print(f"Starting analysis for {coin}...")
    
    initial_state = {"coin": coin}
    
    print("Running workflow... This may take a moment.")
    try:
        final_state = graph.invoke(initial_state)
        print("\n\n=== FINAL REPORT ===\n")
        print(final_state.get("report", "No report generated."))
    except Exception as e:
        print(f"An error occurred during execution: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Crypto Analysis Agent")
    parser.add_argument("coin", type=str, default="bitcoin", nargs="?", help="Cryptocurrency to analyze (e.g. bitcoin, ethereum)")
    
    args = parser.parse_args()
    
    run_analysis(args.coin)
