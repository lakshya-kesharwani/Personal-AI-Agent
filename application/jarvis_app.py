"""
Jarvis Application

Console interface for Jarvis V8.
"""

from agent.orchestrator import Orchestrator


class JarvisApp:

    def __init__(self):

        print("=" * 60)
        print("🚀 Jarvis V8 Started")
        print("Type 'exit' to quit.")
        print("=" * 60)

        self.agent = Orchestrator()

    def run(self):

        while True:

            try:

                query = input("\n🧑 You: ").strip()

                if not query:
                    continue

                if query.lower() in ["exit", "quit"]:

                    print("\n👋 Goodbye!")
                    break

                response = self.agent.run(query)

                print(f"\n🤖 Jarvis: {response}")

            except KeyboardInterrupt:

                print("\n\n👋 Interrupted by user.")
                break

            except Exception as e:

                print(f"\n❌ Error: {e}")