#!/usr/bin/env python3
"""
thought-to-thread: Transform raw thoughts into viral social media content.

A CLI tool that takes your rough notes, voice memo transcripts, or braindumps
and generates polished social media posts ready to publish.

Built with AI. Part of the "Built with AI Today" daily project series.
"""

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Optional

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

try:
    from anthropic import Anthropic
    HAS_ANTHROPIC = True
except ImportError:
    HAS_ANTHROPIC = False

# ANSI colors for dark mode terminal aesthetics
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    END = '\033[0m'

def print_header():
    """Print the cool ASCII header."""
    header = f"""
{Colors.CYAN}{Colors.BOLD}
  ╔══════════════════════════════════════════════════════════════╗
  ║  ████████╗██╗  ██╗ ██████╗ ██╗   ██╗ ██████╗ ██╗  ██╗████████╗  ║
  ║  ╚══██╔══╝██║  ██║██╔═══██╗██║   ██║██╔════╝ ██║  ██║╚══██╔══╝  ║
  ║     ██║   ███████║██║   ██║██║   ██║██║  ███╗███████║   ██║     ║
  ║     ██║   ██╔══██║██║   ██║██║   ██║██║   ██║██╔══██║   ██║     ║
  ║     ██║   ██║  ██║╚██████╔╝╚██████╔╝╚██████╔╝██║  ██║   ██║     ║
  ║     ╚═╝   ╚═╝  ╚═╝ ╚═════╝  ╚═════╝  ╚═════╝ ╚═╝  ╚═╝   ╚═╝     ║
  ║                      → TO THREAD →                              ║
  ╚══════════════════════════════════════════════════════════════╝
{Colors.END}
{Colors.DIM}  Transform raw thoughts into viral social content{Colors.END}
"""
    print(header)

def get_client():
    """Get the AI client (OpenAI preferred, Anthropic fallback)."""
    if HAS_OPENAI and os.environ.get('OPENAI_API_KEY'):
        return 'openai', OpenAI()
    elif HAS_ANTHROPIC and os.environ.get('ANTHROPIC_API_KEY'):
        return 'anthropic', Anthropic()
    else:
        print(f"{Colors.RED}Error: No API key found.{Colors.END}")
        print(f"Set either OPENAI_API_KEY or ANTHROPIC_API_KEY environment variable.")
        sys.exit(1)

def generate_with_openai(client, prompt: str, system_prompt: str) -> str:
    """Generate content using OpenAI."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=2000
    )
    return response.choices[0].message.content

def generate_with_anthropic(client, prompt: str, system_prompt: str) -> str:
    """Generate content using Anthropic."""
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=2000,
        system=system_prompt,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.content[0].text

def generate_content(raw_thoughts: str, platform: str, style: str = "engaging") -> dict:
    """Generate social media content from raw thoughts."""

    provider, client = get_client()

    system_prompts = {
        "twitter_thread": """You are a viral Twitter thread writer. Convert raw thoughts into a compelling thread.

Rules:
- First tweet must hook immediately (no "Thread:" or "1/")
- Each tweet under 280 characters
- Use line breaks between tweets
- Add relevant emojis sparingly
- End with a call to action or thought-provoking question
- Number tweets after the first one (2/, 3/, etc.)
- Keep it authentic, not corporate
- Maximum 10 tweets

Output format: Just the tweets, separated by blank lines.""",

        "single_tweet": """You are a viral tweet writer. Convert raw thoughts into ONE perfect tweet.

Rules:
- Must be under 280 characters
- Hook in the first few words
- Be provocative or insightful
- Add 1-2 relevant emojis max
- No hashtags unless they're genuinely relevant
- Be authentic, not salesy

Output format: Just the single tweet, nothing else.""",

        "linkedin": """You are a LinkedIn content strategist. Convert raw thoughts into a compelling LinkedIn post.

Rules:
- Strong opening hook (first line is everything)
- Use line breaks for readability
- Tell a story or share an insight
- Professional but human voice
- End with a question to drive engagement
- 1300 characters max
- Emojis okay but professional
- No "I'm excited to announce" cringe

Output format: Just the post, nothing else.""",

        "instagram": """You are an Instagram caption writer. Convert raw thoughts into a scroll-stopping caption.

Rules:
- Hook in first line (it shows in preview)
- Tell a micro-story or share a hot take
- Use line breaks for readability
- Add a call to action
- Include 3-5 relevant hashtags at the end
- Authentic voice, not influencer cringe
- 2200 characters max

Output format: Just the caption with hashtags, nothing else."""
    }

    style_modifiers = {
        "engaging": "Make it engaging and conversation-starting.",
        "controversial": "Make it provocative and spark debate (without being offensive).",
        "educational": "Make it informative and actionable.",
        "story": "Frame it as a personal story or anecdote.",
        "hacker": "Tech/hacker vibes. Direct, no fluff, insider knowledge feel."
    }

    system_prompt = system_prompts.get(platform, system_prompts["single_tweet"])
    system_prompt += f"\n\nStyle: {style_modifiers.get(style, style_modifiers['engaging'])}"

    user_prompt = f"""Transform these raw thoughts into {platform.replace('_', ' ')} content:

---
{raw_thoughts}
---

Generate the content now."""

    if provider == 'openai':
        content = generate_with_openai(client, user_prompt, system_prompt)
    else:
        content = generate_with_anthropic(client, user_prompt, system_prompt)

    return {
        "platform": platform,
        "style": style,
        "content": content.strip()
    }

def print_result(result: dict, copy_to_clipboard: bool = False):
    """Pretty print the generated content."""
    platform_colors = {
        "twitter_thread": Colors.BLUE,
        "single_tweet": Colors.BLUE,
        "linkedin": Colors.CYAN,
        "instagram": Colors.YELLOW
    }

    platform_names = {
        "twitter_thread": "Twitter Thread",
        "single_tweet": "Tweet",
        "linkedin": "LinkedIn Post",
        "instagram": "Instagram Caption"
    }

    color = platform_colors.get(result["platform"], Colors.GREEN)
    name = platform_names.get(result["platform"], result["platform"])

    print(f"\n{color}{Colors.BOLD}━━━ {name} ({result['style']}) ━━━{Colors.END}\n")
    print(result["content"])
    print(f"\n{color}{'━' * 50}{Colors.END}")

    # Character count
    char_count = len(result["content"])
    if result["platform"] == "single_tweet":
        limit = 280
        status = f"{Colors.GREEN}✓" if char_count <= limit else f"{Colors.RED}✗ (over limit!)"
        print(f"{Colors.DIM}Characters: {char_count}/{limit} {status}{Colors.END}")
    elif result["platform"] == "linkedin":
        limit = 3000
        print(f"{Colors.DIM}Characters: {char_count}/{limit}{Colors.END}")

    if copy_to_clipboard:
        try:
            import subprocess
            subprocess.run(['pbcopy'], input=result["content"].encode(), check=True)
            print(f"{Colors.GREEN}✓ Copied to clipboard!{Colors.END}")
        except:
            pass

def main():
    parser = argparse.ArgumentParser(
        description="Transform raw thoughts into viral social media content.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  thought-to-thread "I realized today that most people..."
  thought-to-thread -f notes.txt -p linkedin
  thought-to-thread -p thread -s hacker "Just shipped a feature..."
  echo "My hot take is..." | thought-to-thread -p tweet

Platforms: tweet, thread, linkedin, instagram
Styles: engaging, controversial, educational, story, hacker
        """
    )

    parser.add_argument(
        "thoughts",
        nargs="?",
        help="Your raw thoughts (or use -f for file input)"
    )

    parser.add_argument(
        "-f", "--file",
        type=str,
        help="Read thoughts from a file"
    )

    parser.add_argument(
        "-p", "--platform",
        choices=["tweet", "thread", "linkedin", "instagram", "all"],
        default="tweet",
        help="Target platform (default: tweet)"
    )

    parser.add_argument(
        "-s", "--style",
        choices=["engaging", "controversial", "educational", "story", "hacker"],
        default="engaging",
        help="Content style (default: engaging)"
    )

    parser.add_argument(
        "-o", "--output",
        type=str,
        help="Save output to file (JSON format)"
    )

    parser.add_argument(
        "-c", "--copy",
        action="store_true",
        help="Copy result to clipboard (macOS only)"
    )

    parser.add_argument(
        "--no-header",
        action="store_true",
        help="Skip the ASCII header"
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Output as JSON (for piping)"
    )

    args = parser.parse_args()

    # Get input
    if args.file:
        with open(args.file, 'r') as f:
            raw_thoughts = f.read()
    elif args.thoughts:
        raw_thoughts = args.thoughts
    elif not sys.stdin.isatty():
        raw_thoughts = sys.stdin.read()
    else:
        parser.print_help()
        sys.exit(1)

    if not raw_thoughts.strip():
        print(f"{Colors.RED}Error: No thoughts provided.{Colors.END}")
        sys.exit(1)

    # Print header
    if not args.no_header and not args.json:
        print_header()

    # Map short names to full names
    platform_map = {
        "tweet": "single_tweet",
        "thread": "twitter_thread",
        "linkedin": "linkedin",
        "instagram": "instagram"
    }

    platforms = ["single_tweet", "twitter_thread", "linkedin", "instagram"] if args.platform == "all" else [platform_map.get(args.platform, args.platform)]

    results = []

    for platform in platforms:
        if not args.json:
            print(f"\n{Colors.DIM}Generating {platform.replace('_', ' ')}...{Colors.END}")

        result = generate_content(raw_thoughts, platform, args.style)
        results.append(result)

        if not args.json:
            print_result(result, args.copy and len(platforms) == 1)

    # Handle output
    if args.json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))

    if args.output:
        with open(args.output, 'w') as f:
            json.dump(results, f, indent=2)
        if not args.json:
            print(f"\n{Colors.GREEN}✓ Saved to {args.output}{Colors.END}")

    if args.copy and len(platforms) > 1:
        # Copy all to clipboard
        try:
            import subprocess
            all_content = "\n\n---\n\n".join([r["content"] for r in results])
            subprocess.run(['pbcopy'], input=all_content.encode(), check=True)
            print(f"\n{Colors.GREEN}✓ All content copied to clipboard!{Colors.END}")
        except:
            pass

if __name__ == "__main__":
    main()
