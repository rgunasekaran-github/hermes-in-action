#!/usr/bin/env python3
"""
A simple example script demonstrating how to use Hermes Agent tools
"""

from hermes_tools import web_search, write_file, read_file

def main():
    """Demonstrate basic Hermes agent capabilities"""
    print("🤖 Hermes Agent Example Script")
    print("=" * 40)
    
    # Example 1: Web search
    print("\n🔍 Searching for latest AI news...")
    try:
        results = web_search(query="latest AI agent frameworks 2024", limit=3)
        if results and "data" in results and "web" in results["data"]:
            for i, result in enumerate(results["data"]["web"][:3], 1):
                print(f"{i}. {result['title']}")
                print(f"   {result['url']}")
        else:
            print("  No results found")
    except Exception as e:
        print(f"  Search error: {e}")
    
    # Example 2: File operations
    print("\n📝 Creating a sample note...")
    note_content = """# AI Agent Notes

## Today's Ideas
- Explore multi-agent workflows
- Investigate memory optimization techniques
- Review latest LLM benchmarks

## Action Items
- [ ] Review Hermes skills documentation
- [ ] Experiment with cron job automation
- [ ] Test new skill development

*Created with Hermes Agent*"""
    
    try:
        result = write_file(path="ai-agent-notes.md", content=note_content)
        if result and "success" in result:
            print("  ✓ Created ai-agent-notes.md")
        else:
            print(f"  ✗ Failed to create note: {result}")
    except Exception as e:
        print(f"  ✗ File error: {e}")
    
    # Example 3: Reading files
    print("\n📖 Reading the note we just created...")
    try:
        content = read_file(path="ai-agent-notes.md", limit=10)
        if content and "content" in content:
            lines = content["content"].split('\n')[:10]
            for line in lines:
                print(f"  {line}")
        else:
            print("  Could not read file")
    except Exception as e:
        print(f"  Read error: {e}")
    
    print("\n✨ Example completed!")

if __name__ == "__main__":
    main()