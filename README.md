# thought-to-thread 🧵

> Transform raw thoughts into viral social media content.

A CLI tool that takes your rough notes, voice memo transcripts, or braindumps and generates polished social media posts ready to publish.

```
  ╔══════════════════════════════════════════════════════════════╗
  ║  THOUGHT → TO THREAD →                                        ║
  ╚══════════════════════════════════════════════════════════════╝
```

## Why?

You have ideas throughout the day. You jot down notes. You talk to yourself (via voice memos or Limitless pendant). But turning those raw thoughts into polished, viral-worthy content is a pain.

**thought-to-thread** does the heavy lifting:
- Takes your raw, unfiltered thoughts
- Transforms them into platform-optimized content
- Handles formatting, hooks, and engagement triggers
- Works with Twitter threads, single tweets, LinkedIn posts, and Instagram captions

## Installation

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/2026-02-01-thought-to-thread.git
cd 2026-02-01-thought-to-thread

# Install dependencies
pip install -r requirements.txt

# Set your API key (OpenAI or Anthropic)
export OPENAI_API_KEY="sk-..."
# OR
export ANTHROPIC_API_KEY="sk-ant-..."

# Make it executable (optional)
chmod +x thought_to_thread.py
```

## Usage

### Quick Examples

```bash
# Generate a tweet from a thought
python thought_to_thread.py "Most people think AI will replace them. But the ones who learn to use it will replace those who don't."

# Generate a Twitter thread
python thought_to_thread.py -p thread "I spent 3 years building a startup the wrong way. Here's what I learned..."

# Generate LinkedIn post from a file
python thought_to_thread.py -f notes.txt -p linkedin

# All platforms at once
python thought_to_thread.py -p all "The future of work is..."

# Hacker vibes style
python thought_to_thread.py -p tweet -s hacker "Just discovered that most APIs don't..."

# Pipe from other commands
echo "Today I realized that..." | python thought_to_thread.py -p thread

# Copy to clipboard automatically
python thought_to_thread.py -c "My hot take is..."

# Save to file
python thought_to_thread.py -o content.json -p all "Raw thought here"
```

### Platforms

| Flag | Platform | Best For |
|------|----------|----------|
| `tweet` | Single Tweet | Quick takes, hot opinions |
| `thread` | Twitter Thread | Stories, tutorials, breakdowns |
| `linkedin` | LinkedIn Post | Professional insights, career stuff |
| `instagram` | Instagram Caption | Stories with hashtags |
| `all` | All Platforms | When you want options |

### Styles

| Style | Description |
|-------|-------------|
| `engaging` | Conversation-starting, relatable |
| `controversial` | Provocative, debate-sparking |
| `educational` | Informative, actionable |
| `story` | Personal narrative style |
| `hacker` | Tech/insider vibes, direct |

### Full Options

```bash
python thought_to_thread.py --help

usage: thought_to_thread.py [-h] [-f FILE] [-p {tweet,thread,linkedin,instagram,all}]
                            [-s {engaging,controversial,educational,story,hacker}]
                            [-o OUTPUT] [-c] [--no-header] [--json]
                            [thoughts]

Arguments:
  thoughts              Your raw thoughts (or use -f for file input)

Options:
  -f, --file FILE       Read thoughts from a file
  -p, --platform        Target platform (default: tweet)
  -s, --style           Content style (default: engaging)
  -o, --output FILE     Save output to file (JSON format)
  -c, --copy            Copy result to clipboard (macOS only)
  --no-header           Skip the ASCII header
  --json                Output as JSON (for piping)
```

## Example Output

**Input:**
```
I've been a one-man agency for 2 years now. Everyone said I needed to hire. I didn't listen. Instead, I automated everything with AI. Now I do the work of a 10-person team. The future isn't hiring - it's leveraging.
```

**Tweet Output:**
```
Everyone told me to hire for my agency.

I didn't listen.

Instead, I automated everything with AI.

2 years later, I do the work of a 10-person team.

The future isn't hiring—it's leveraging.

What are you automating? 👇
```

## Integrations

### With Limitless Pendant

```bash
# Get today's transcript and generate content
limitless lifelogs --today | python thought_to_thread.py -p thread
```

### With Voice Memos

```bash
# Transcribe and generate
whisper voice_memo.m4a -o - | python thought_to_thread.py -p linkedin
```

### With Notes Apps

```bash
# From file
python thought_to_thread.py -f ~/notes/daily-thoughts.txt -p all
```

## Part of "Built with AI Today"

This project was built overnight as part of a daily AI project challenge. Every day, a new working app gets built and shipped.

Follow the journey: [Your Social Handle]

---

**Built with AI. Shipped while you slept.** 🌙
