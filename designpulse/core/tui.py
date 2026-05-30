"""
Interactive Terminal UI for DesignPulse-CLI
Provides a beautiful TUI experience for aesthetics analysis.
Uses only Python standard library (curses-like approach with escape codes).
"""

import os
import sys
import time
from typing import List, Optional, Callable

from .analyzer import AestheticsReport, AestheticsAnalyzer
from .exporter import ReportExporter
from ..styles.presets import DesignStyle, get_style, list_styles, get_style_names


# ANSI Color Codes
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"
    UNDERLINE = "\033[4m"

    # Foreground
    BLACK = "\033[30m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"
    WHITE = "\033[37m"
    GRAY = "\033[90m"

    # Background
    BG_BLACK = "\033[40m"
    BG_RED = "\033[41m"
    BG_GREEN = "\033[42m"
    BG_BLUE = "\033[44m"
    BG_CYAN = "\033[46m"
    BG_WHITE = "\033[47m"
    BG_GRAY = "\033[100m"


def clear_screen():
    """Clear the terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


def move_cursor(row: int, col: int):
    """Move cursor to specific position."""
    sys.stdout.write(f"\033[{row};{col}H")


def print_banner():
    """Print the DesignPulse banner."""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗
║                                                          ║
║   🎨 DesignPulse-CLI  v1.0.0                            ║
║   AI Code Aesthetics Enhancement Engine                  ║
║                                                          ║
║   Lightweight Terminal AI Frontend Code                 ║
║   Aesthetics Detection & Optimization Engine             ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)


def print_section(title: str, emoji: str = "📋"):
    """Print a section header."""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{emoji} {title}{Colors.RESET}")
    print(f"{Colors.DIM}{'─' * 56}{Colors.RESET}")


def print_success(msg: str):
    """Print a success message."""
    print(f"{Colors.GREEN}✅ {msg}{Colors.RESET}")


def print_warning(msg: str):
    """Print a warning message."""
    print(f"{Colors.YELLOW}⚠️  {msg}{Colors.RESET}")


def print_error(msg: str):
    """Print an error message."""
    print(f"{Colors.RED}❌ {msg}{Colors.RESET}")


def print_info(msg: str):
    """Print an info message."""
    print(f"{Colors.BLUE}ℹ️  {msg}{Colors.RESET}")


def print_score_card(score: float, grade: str, label: str = "Overall Score"):
    """Print a visual score card."""
    # Score bar
    width = 30
    filled = int(score / 100 * width)
    empty = width - filled

    if score >= 80:
        color = Colors.GREEN
        bar_char = "█"
    elif score >= 60:
        color = Colors.YELLOW
        bar_char = "▓"
    elif score >= 40:
        color = Colors.MAGENTA
        bar_char = "▒"
    else:
        color = Colors.RED
        bar_char = "░"

    bar = f"{color}{bar_char * filled}{Colors.DIM}{'░' * empty}{Colors.RESET}"

    print(f"\n  {Colors.BOLD}{label}:{Colors.RESET} {color}{Colors.BOLD}{score}/100{Colors.RESET} (Grade: {color}{Colors.BOLD}{grade}{Colors.RESET})")
    print(f"  {bar}")


def print_style_preview(style: DesignStyle):
    """Print a design style preview."""
    print(f"\n  {style.emoji} {Colors.BOLD}{style.display_name}{Colors.RESET}")
    print(f"  {Colors.DIM}{style.description}{Colors.RESET}")

    # Color swatches
    palette = style.color_palette
    print(f"\n  🎨 Color Palette:")
    colors = [
        ("Primary", palette.primary),
        ("Secondary", palette.secondary),
        ("Accent", palette.accent),
        ("Background", palette.background),
        ("Surface", palette.surface),
        ("Text", palette.text_primary),
    ]
    for name, color in colors:
        print(f"    {name:<12} {Colors.DIM}████{Colors.RESET} {color}")

    # Typography
    typo = style.typography
    print(f"\n  ✏️  Typography:")
    print(f"    Heading: {typo.heading_font}")
    print(f"    Body:    {typo.body_font}")

    # Spacing
    spacing = style.spacing
    print(f"\n  📐 Spacing Scale: {spacing.scale}")

    # Tips
    if style.tips:
        print(f"\n  💡 Key Tips:")
        for tip in style.tips[:3]:
            print(f"    • {tip}")


def prompt_choice(prompt: str, options: List[str], default: int = 0) -> int:
    """Prompt user to choose from options. Returns index."""
    print(f"\n{Colors.BOLD}{prompt}{Colors.RESET}")
    for i, option in enumerate(options):
        marker = f" {Colors.GREEN}→{Colors.RESET} " if i == default else "  "
        print(f"  {marker}{Colors.BOLD}{i + 1}.{Colors.RESET} {option}")
    print()

    try:
        choice = input(f"  {Colors.CYAN}Enter choice [1-{len(options)}] (default: {default + 1}): {Colors.RESET}").strip()
        if not choice:
            return default
        idx = int(choice) - 1
        if 0 <= idx < len(options):
            return idx
        return default
    except (ValueError, EOFError, KeyboardInterrupt):
        return default


def prompt_yes_no(prompt: str, default: bool = True) -> bool:
    """Prompt yes/no question."""
    hint = "Y/n" if default else "y/N"
    try:
        answer = input(f"  {Colors.CYAN}{prompt} [{hint}]: {Colors.RESET}").strip().lower()
        if not answer:
            return default
        return answer in ("y", "yes")
    except (EOFError, KeyboardInterrupt):
        return default


def prompt_input(prompt: str, default: str = "") -> str:
    """Prompt for text input."""
    try:
        answer = input(f"  {Colors.CYAN}{prompt}{Colors.RESET} [{Colors.DIM}{default}{Colors.RESET}]: ").strip()
        return answer or default
    except (EOFError, KeyboardInterrupt):
        return default


def animate_progress(message: str, duration: float = 1.0, steps: int = 10):
    """Show an animated progress indicator."""
    chars = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
    step_time = duration / steps

    for i in range(steps):
        char = chars[i % len(chars)]
        progress = (i + 1) / steps * 100
        bar_width = 20
        filled = int(progress / 100 * bar_width)
        bar = f"{Colors.CYAN}{'█' * filled}{'░' * (bar_width - filled)}{Colors.RESET}"

        sys.stdout.write(
            f"\r  {Colors.CYAN}{char}{Colors.RESET} {message} {bar} {progress:.0f}%"
        )
        sys.stdout.flush()
        time.sleep(step_time)

    sys.stdout.write(f"\r  {Colors.GREEN}✅{Colors.RESET} {message} {'█' * bar_width} 100%\n")
    sys.stdout.flush()


def display_report_interactive(report: AestheticsReport):
    """Display an analysis report with interactive elements."""
    exporter = ReportExporter()

    # Print full terminal report
    print(exporter.to_terminal(report, use_color=True))

    # Offer export options
    print(f"\n{Colors.BOLD}📁 Export Options:{Colors.RESET}")
    print(f"  1. Save as Markdown (.md)")
    print(f"  2. Save as JSON (.json)")
    print(f"  3. Save as HTML (.html)")
    print(f"  4. Copy score summary to clipboard")
    print(f"  5. Skip")

    try:
        choice = input(f"\n  {Colors.CYAN}Choose export option [1-5] (default: 5): {Colors.RESET}").strip()
    except (EOFError, KeyboardInterrupt):
        choice = "5"

    filename_base = os.path.splitext(report.filename)[0]

    if choice == "1":
        path = f"{filename_base}_designpulse_report.md"
        exporter.export(report, format="markdown", output_path=path)
        print_success(f"Report saved to: {path}")
    elif choice == "2":
        path = f"{filename_base}_designpulse_report.json"
        exporter.export(report, format="json", output_path=path)
        print_success(f"Report saved to: {path}")
    elif choice == "3":
        path = f"{filename_base}_designpulse_report.html"
        exporter.export(report, format="html", output_path=path)
        print_success(f"Report saved to: {path}")
    elif choice == "4":
        summary = f"DesignPulse Score: {report.overall_score}/100 ({report.grade}) - {report.filename}"
        print_info(f"Summary: {summary}")
    else:
        print_info("Export skipped.")


def show_style_explorer():
    """Interactive design style explorer."""
    clear_screen()
    print_banner()

    print_section("Design Style Explorer", "🎨")
    print("  Browse built-in design style presets for inspiration.\n")

    styles = list_styles()
    style_names = [f"{s.emoji} {s.display_name}" for s in styles]

    while True:
        idx = prompt_choice("Select a style to preview:", style_names)
        style = styles[idx]

        clear_screen()
        print_banner()
        print_section(f"Style: {style.display_name}", style.emoji)
        print_style_preview(style)

        # Show CSS variables
        if style.css_custom_properties:
            print(f"\n  📋 CSS Custom Properties:")
            for prop, value in sorted(style.css_custom_properties.items()):
                print(f"    {Colors.CYAN}{prop}{Colors.RESET}: {value}")

        # Show anti-patterns
        if style.anti_patterns:
            print(f"\n  🚫 Anti-Patterns to Avoid:")
            for pattern in style.anti_patterns[:5]:
                print(f"    • {pattern}")

        print()
        if not prompt_yes_no("Explore another style?", default=False):
            break

    clear_screen()
    print_banner()


def show_skill_export(style_name: Optional[str] = None):
    """Generate and display a skill file for AI coding agents."""
    from ..styles.presets import ALL_STYLES

    clear_screen()
    print_banner()

    print_section("AI Agent Skill Export", "🤖")
    print("  Generate a SKILL.md file to inject design taste into AI coding agents.\n")

    if style_name is None:
        style_names = [f"{s.emoji} {s.display_name}" for s in list_styles()]
        idx = prompt_choice("Select a design style:", style_names)
        style = list_styles()[idx]
    else:
        style = get_style(style_name)
        if not style:
            print_error(f"Style '{style_name}' not found.")
            return

    # Generate SKILL.md content
    skill_content = generate_skill_file(style)

    print(f"\n{Colors.BOLD}📋 Generated SKILL.md:{Colors.RESET}")
    print(f"{Colors.DIM}{'─' * 56}{Colors.RESET}")
    print(skill_content)
    print(f"{Colors.DIM}{'─' * 56}{Colors.RESET}")

    if prompt_yes_no("Save SKILL.md to current directory?", default=True):
        with open("SKILL.md", "w", encoding="utf-8") as f:
            f.write(skill_content)
        print_success("SKILL.md saved to current directory!")


def generate_skill_file(style: DesignStyle) -> str:
    """Generate a SKILL.md file content for a design style."""
    lines = []
    lines.append(f"# Design Skill: {style.display_name}")
    lines.append(f"\n## Overview")
    lines.append(f"\n{style.description}")
    lines.append(f"\n## Color Palette")
    p = style.color_palette
    lines.append(f"\n- **Primary:** `{p.primary}`")
    lines.append(f"- **Secondary:** `{p.secondary}`")
    lines.append(f"- **Accent:** `{p.accent}`")
    lines.append(f"- **Background:** `{p.background}`")
    lines.append(f"- **Surface:** `{p.surface}`")
    lines.append(f"- **Text Primary:** `{p.text_primary}`")
    lines.append(f"- **Text Secondary:** `{p.text_secondary}`")
    lines.append(f"- **Success:** `{p.success}`")
    lines.append(f"- **Warning:** `{p.warning}`")
    lines.append(f"- **Error:** `{p.error}`")
    lines.append(f"- **Border:** `{p.border}`")
    lines.append(f"\n## Typography")
    t = style.typography
    lines.append(f"\n- **Heading Font:** {t.heading_font}")
    lines.append(f"- **Body Font:** {t.body_font}")
    lines.append(f"- **Mono Font:** {t.mono_font}")
    lines.append(f"- **Heading Weight:** {t.heading_weight}")
    lines.append(f"- **Body Weight:** {t.body_weight}")
    lines.append(f"- **Line Height (Heading):** {t.line_height_heading}")
    lines.append(f"- **Line Height (Body):** {t.line_height_body}")
    lines.append(f"- **Type Scale Ratio:** {t.scale_ratio}")
    lines.append(f"\n## Spacing System")
    s = style.spacing
    lines.append(f"\n- **Base Unit:** {s.base_unit}px")
    lines.append(f"- **Scale:** {s.scale}")
    lines.append(f"- **Standard Padding:** {s.padding_standard}")
    lines.append(f"- **Standard Margin:** {s.margin_standard}")
    lines.append(f"- **Standard Gap:** {s.gap_standard}")
    lines.append(f"\n## Animation & Motion")
    a = style.animation
    lines.append(f"\n- **Transition Duration:** {a.transition_duration}")
    lines.append(f"- **Easing:** {a.easing_function}")
    lines.append(f"- **Hover Scale:** {a.hover_scale}")
    lines.append(f"- **Fade Duration:** {a.fade_duration}")
    lines.append(f"- **Respects Reduced Motion:** {'Yes' if a.prefers_reduced_motion else 'No'}")
    lines.append(f"\n## Layout Patterns")
    for pattern in style.layout_patterns:
        lines.append(f"- {pattern}")
    lines.append(f"\n## Anti-Patterns (Avoid These)")
    for pattern in style.anti_patterns:
        lines.append(f"- ❌ {pattern}")
    lines.append(f"\n## CSS Custom Properties")
    lines.append(f"\n```css")
    lines.append(f":root {{")
    for prop, value in sorted(style.css_custom_properties.items()):
        lines.append(f"  {prop}: {value};")
    lines.append(f"}}")
    lines.append(f"```")
    lines.append(f"\n## Design Tips")
    for i, tip in enumerate(style.tips, 1):
        lines.append(f"\n{i}. {tip}")
    lines.append(f"\n---")
    lines.append(f"\n*Generated by DesignPulse-CLI v1.0.0*")

    return "\n".join(lines)
