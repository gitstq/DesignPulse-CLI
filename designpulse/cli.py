#!/usr/bin/env python3
"""
DesignPulse-CLI - AI Code Aesthetics Enhancement Engine
Command-line interface for analyzing and improving frontend code design quality.

Usage:
    designpulse analyze <file_or_dir> [--style STYLE] [--format FORMAT] [--output PATH]
    designpulse styles [list|show NAME]
    designpulse skill [--style STYLE] [--output PATH]
    designpulse demo
    designpulse version

Zero-dependency, pure Python implementation.
"""

import sys
import os
import argparse

# Add parent directory to path for package imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from designpulse import __version__
from designpulse.core.analyzer import AestheticsAnalyzer
from designpulse.core.exporter import ReportExporter
from designpulse.core.tui import (
    print_banner,
    print_section,
    print_success,
    print_warning,
    print_error,
    print_info,
    clear_screen,
    animate_progress,
    display_report_interactive,
    show_style_explorer,
    show_skill_export,
    prompt_yes_no,
    generate_skill_file,
)
from designpulse.styles.presets import (
    get_style,
    list_styles,
    get_style_names,
    DesignStyle,
)


def cmd_analyze(args):
    """Handle the 'analyze' command."""
    target = args.target
    style_name = args.style
    output_format = args.format
    output_path = args.output
    recursive = args.recursive
    no_color = args.no_color
    interactive = args.interactive

    if not os.path.exists(target):
        print_error(f"Path not found: {target}")
        sys.exit(1)

    # Determine files to analyze
    supported_extensions = {".html", ".htm", ".css", ".jsx", ".tsx", ".vue", ".svelte", ".scss", ".less"}
    files_to_analyze = []

    if os.path.isfile(target):
        ext = os.path.splitext(target)[1].lower()
        if ext in supported_extensions:
            files_to_analyze.append(target)
        else:
            print_warning(f"Unsupported file type: {ext}. Supported: {', '.join(sorted(supported_extensions))}")
            sys.exit(1)
    elif os.path.isdir(target):
        if recursive:
            for root, dirs, filenames in os.walk(target):
                for fn in filenames:
                    ext = os.path.splitext(fn)[1].lower()
                    if ext in supported_extensions:
                        files_to_analyze.append(os.path.join(root, fn))
        else:
            for fn in os.listdir(target):
                fp = os.path.join(target, fn)
                if os.path.isfile(fp):
                    ext = os.path.splitext(fn)[1].lower()
                    if ext in supported_extensions:
                        files_to_analyze.append(fp)

    if not files_to_analyze:
        print_warning(f"No supported frontend files found in: {target}")
        sys.exit(1)

    # Print banner
    if not no_color:
        print_banner()

    print_section(f"Analyzing {len(files_to_analyze)} file(s)", "🔍")

    # Get style reference if specified
    style = get_style(style_name) if style_name else None
    if style_name and not style:
        print_warning(f"Style '{style_name}' not found. Using default analysis.")
        print_info(f"Available styles: {', '.join(get_style_names())}")

    # Analyze files
    analyzer = AestheticsAnalyzer()
    exporter = ReportExporter()

    all_reports = []

    for filepath in files_to_analyze:
        filename = os.path.basename(filepath)
        animate_progress(f"Analyzing {filename}", duration=0.5, steps=5)

        try:
            report = analyzer.analyze_file(filepath)
            all_reports.append(report)
        except Exception as e:
            print_error(f"Failed to analyze {filename}: {e}")
            continue

    if not all_reports:
        print_error("No files were successfully analyzed.")
        sys.exit(1)

    # Output results
    if len(all_reports) == 1:
        report = all_reports[0]

        if interactive:
            display_report_interactive(report)
        else:
            use_color = not no_color
            content = exporter.export(
                report,
                format=output_format,
                output_path=output_path,
                use_color=use_color,
            )
            if not output_path:
                print(content)
            else:
                print_success(f"Report saved to: {output_path}")
    else:
        # Multiple files - print summary
        print(f"\n{Colors.BOLD}📊 Analysis Summary ({len(all_reports)} files){Colors.RESET}")
        print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")

        # Import Colors for multi-file mode
        from designpulse.core.tui import Colors

        total_score = 0
        for report in all_reports:
            total_score += report.overall_score
            grade = report.grade
            from designpulse.core.tui import Colors as C
            grade_color = {
                "A": C.GREEN, "B": C.BLUE, "C": C.YELLOW, "D": C.RED, "F": C.RED
            }.get(grade, C.RESET)

            print(
                f"  {report.filename:<40} "
                f"{grade_color}{report.overall_score:>5.0f}/100 ({grade}){C.RESET} "
                f"{report.issue_count} issues"
            )

        avg_score = total_score / len(all_reports)
        avg_grade = "A" if avg_score >= 90 else "B" if avg_score >= 80 else "C" if avg_score >= 70 else "D" if avg_score >= 60 else "F"

        print(f"{Colors.DIM}{'─' * 60}{Colors.RESET}")
        print(f"  {Colors.BOLD}Average:{Colors.RESET} {avg_score:.1f}/100 (Grade: {avg_grade})")

        # Export all reports if output path specified
        if output_path:
            for report in all_reports:
                base = os.path.splitext(report.filename)[0]
                ext_map = {"markdown": ".md", "json": ".json", "html": ".html"}
                ext = ext_map.get(output_format, ".txt")
                path = os.path.join(os.path.dirname(output_path) or ".", f"{base}_report{ext}")
                exporter.export(report, format=output_format, output_path=path)
            print_success(f"All reports saved to: {os.path.dirname(output_path) or '.'}")


def cmd_styles(args):
    """Handle the 'styles' command."""
    action = args.action
    style_name = args.name

    if action == "list" or not action:
        print_banner()
        print_section("Available Design Styles", "🎨")

        styles = list_styles()
        for style in styles:
            print(f"\n  {style.emoji} {Colors.BOLD}{style.display_name}{Colors.RESET} ({style.name})")
            print(f"     {Colors.DIM}{style.description[:80]}{Colors.RESET}")

        print(f"\n  {Colors.DIM}Total: {len(styles)} styles{Colors.RESET}")
        print(f"\n  Use 'designpulse styles show <name>' for details")

    elif action == "show":
        if not style_name:
            print_error("Please specify a style name. Use 'designpulse styles list' to see available styles.")
            sys.exit(1)

        style = get_style(style_name)
        if not style:
            print_error(f"Style '{style_name}' not found.")
            print_info(f"Available styles: {', '.join(get_style_names())}")
            sys.exit(1)

        print_banner()
        print_section(f"Style Details: {style.display_name}", style.emoji)

        from designpulse.core.tui import print_style_preview
        print_style_preview(style)

        # Full CSS variables
        if style.css_custom_properties:
            print(f"\n  📋 {Colors.BOLD}CSS Custom Properties:{Colors.RESET}")
            print(f"  {Colors.DIM}{'─' * 52}{Colors.RESET}")
            print(f"  ```css")
            print(f"  :root {{")
            for prop, value in sorted(style.css_custom_properties.items()):
                print(f"    {Colors.CYAN}{prop}{Colors.RESET}: {value};")
            print(f"  }}")
            print(f"  ```")

        # All tips
        if style.tips:
            print(f"\n  💡 {Colors.BOLD}All Design Tips:{Colors.RESET}")
            for i, tip in enumerate(style.tips, 1):
                print(f"  {i}. {tip}")

    elif action == "explore":
        show_style_explorer()


def cmd_skill(args):
    """Handle the 'skill' command."""
    style_name = args.style
    output_path = args.output

    style = get_style(style_name) if style_name else None

    if not style:
        # Interactive selection
        show_skill_export()
    else:
        # Direct generation
        skill_content = generate_skill_file(style)

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(skill_content)
            print_success(f"Skill file saved to: {output_path}")
        else:
            print(skill_content)


def cmd_demo(args):
    """Run a demo analysis with sample code."""
    print_banner()
    print_section("Demo Analysis", "🧪")
    print("  Analyzing a sample of AI-generated frontend code...\n")

    # Sample AI-generated code with common issues
    sample_code = """<!DOCTYPE html>
<html>
<head>
    <title>My Dashboard</title>
    <style>
        body {
            font-family: system-ui, sans-serif;
            background: #ffffff;
            color: #333;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 16px;
        }
        .header {
            text-align: center;
            padding: 16px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 50%;
        }
        .card {
            background: white;
            padding: 16px;
            border-radius: 50%;
            box-shadow: 0 25px 50px rgba(0,0,0,0.25);
            margin: 16px 0;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 16px;
            text-align: center;
        }
        .btn {
            background: #3B82F6;
            color: white;
            padding: 16px;
            border-radius: 50%;
            border: none;
            cursor: pointer;
        }
        .btn:hover {
            background: #2563eb;
        }
        .badge {
            background: #3B82F6;
            color: white;
            padding: 4px 8px;
            border-radius: 50%;
            font-size: 12px;
        }
        .avatar {
            width: 48px;
            height: 48px;
            border-radius: 50%;
        }
        .icon {
            width: 24px;
            height: 24px;
            border-radius: 50%;
        }
        .stat-card {
            padding: 16px;
            text-align: center;
            background: #3B82F6;
            color: white;
            border-radius: 50%;
        }
        .progress {
            height: 8px;
            background: #e5e7eb;
            border-radius: 50%;
        }
        .progress-bar {
            height: 100%;
            background: #3B82F6;
            border-radius: 50%;
            width: 75%;
        }
        .tag {
            background: #dbeafe;
            color: #3B82F6;
            padding: 4px 12px;
            border-radius: 50%;
            font-size: 14px;
        }
        .notification {
            background: #3B82F6;
            color: white;
            padding: 16px;
            border-radius: 50%;
            margin: 16px 0;
            text-align: center;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🚀 Welcome to Dashboard</h1>
            <p>📊 Your analytics overview</p>
        </div>

        <div class="grid">
            <div class="stat-card">
                <h3>📈 Total Users</h3>
                <p>1,234</p>
            </div>
            <div class="stat-card">
                <h3>💰 Revenue</h3>
                <p>$56,789</p>
            </div>
            <div class="stat-card">
                <h3>🎯 Conversion</h3>
                <p>12.5%</p>
            </div>
        </div>

        <div class="card">
            <h2>📋 Recent Activity</h2>
            <div class="progress">
                <div class="progress-bar"></div>
            </div>
            <div style="display: flex; gap: 8px; margin-top: 16px;">
                <span class="tag">🤖 AI</span>
                <span class="tag">🔥 Trending</span>
                <span class="tag">✨ New</span>
                <span class="tag">💡 Feature</span>
            </div>
        </div>

        <div class="notification">
            <p>🔔 You have 3 new notifications</p>
        </div>

        <div style="text-align: center; margin: 16px 0;">
            <button class="btn">🚀 Get Started</button>
        </div>

        <div class="grid">
            <div class="card">
                <img src="user1.jpg" class="avatar">
                <h3>👤 User Profile</h3>
                <p>Admin</p>
            </div>
            <div class="card">
                <img src="chart.png" class="icon">
                <h3>📊 Analytics</h3>
                <p>View Reports</p>
            </div>
            <div class="card">
                <img src="settings.png" class="icon">
                <h3>⚙️ Settings</h3>
                <p>Configure</p>
            </div>
        </div>
    </div>
</body>
</html>"""

    analyzer = AestheticsAnalyzer()
    exporter = ReportExporter()

    animate_progress("Running aesthetics analysis", duration=1.0, steps=10)

    report = analyzer.analyze_string(sample_code, "demo_dashboard.html")

    # Display report
    display_report_interactive(report)


def cmd_version(args):
    """Print version information."""
    print(f"DesignPulse-CLI v{__version__}")
    print(f"AI Code Aesthetics Enhancement Engine")
    print(f"Zero-dependency, pure Python implementation")
    print(f"Python {sys.version.split()[0]}")


# Colors import for multi-file mode
from designpulse.core.tui import Colors


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        prog="designpulse",
        description="🎨 DesignPulse-CLI - AI Code Aesthetics Enhancement Engine",
        epilog="Zero-dependency, pure Python implementation. Analyze and improve your frontend code design quality.",
    )

    parser.add_argument("-v", "--version", action="store_true", help="Show version and exit")

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # analyze command
    analyze_parser = subparsers.add_parser("analyze", help="Analyze frontend code for aesthetics issues")
    analyze_parser.add_argument("target", help="File or directory to analyze")
    analyze_parser.add_argument("-s", "--style", help="Reference design style for comparison")
    analyze_parser.add_argument("-f", "--format", choices=["terminal", "markdown", "json", "html"],
                                default="terminal", help="Output format (default: terminal)")
    analyze_parser.add_argument("-o", "--output", help="Output file path")
    analyze_parser.add_argument("-r", "--recursive", action="store_true", help="Recursively analyze directories")
    analyze_parser.add_argument("--no-color", action="store_true", help="Disable colored output")
    analyze_parser.add_argument("-i", "--interactive", action="store_true", help="Interactive mode with export options")

    # styles command
    styles_parser = subparsers.add_parser("styles", help="Browse and explore design styles")
    styles_parser.add_argument("action", nargs="?", default="list",
                               choices=["list", "show", "explore"], help="Action to perform")
    styles_parser.add_argument("name", nargs="?", help="Style name (for 'show' action)")

    # skill command
    skill_parser = subparsers.add_parser("skill", help="Generate AI agent skill file")
    skill_parser.add_argument("-s", "--style", help="Design style for the skill file")
    skill_parser.add_argument("-o", "--output", help="Output file path")

    # demo command
    demo_parser = subparsers.add_parser("demo", help="Run demo analysis with sample code")

    # version command
    version_parser = subparsers.add_parser("version", help="Show version information")

    args = parser.parse_args()

    # Handle version flag
    if args.version:
        cmd_version(args)
        return

    # Handle no command
    if not args.command:
        parser.print_help()
        print()
        print("Quick Start:")
        print("  designpulse analyze index.html          Analyze a single file")
        print("  designpulse analyze ./src --recursive   Analyze a directory")
        print("  designpulse styles list                 List available styles")
        print("  designpulse styles show minimalist       Show style details")
        print("  designpulse skill --style premium       Generate skill file")
        print("  designpulse demo                        Run demo analysis")
        return

    # Dispatch to command handler
    commands = {
        "analyze": cmd_analyze,
        "styles": cmd_styles,
        "skill": cmd_skill,
        "demo": cmd_demo,
        "version": cmd_version,
    }

    handler = commands.get(args.command)
    if handler:
        handler(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
