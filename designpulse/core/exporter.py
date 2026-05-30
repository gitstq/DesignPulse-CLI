"""
Report Exporter - Export aesthetics reports in multiple formats.
Supports Markdown, JSON, and HTML output formats.
"""

import json
import os
from typing import List, Optional
from datetime import datetime

from .analyzer import (
    AestheticsReport,
    AestheticsIssue,
    DimensionScore,
    Severity,
    Dimension,
)


class ReportExporter:
    """Export aesthetics analysis reports to various formats."""

    SEVERITY_ICONS = {
        Severity.CRITICAL: "🔴",
        Severity.ERROR: "🟠",
        Severity.WARNING: "🟡",
        Severity.INFO: "🔵",
    }

    SEVERITY_LABELS = {
        Severity.CRITICAL: "CRITICAL",
        Severity.ERROR: "ERROR",
        Severity.WARNING: "WARNING",
        Severity.INFO: "INFO",
    }

    DIMENSION_ICONS = {
        Dimension.COLOR_HARMONY: "🎨",
        Dimension.TYPOGRAPHY: "✏️",
        Dimension.SPACING_LAYOUT: "📐",
        Dimension.VISUAL_HIERARCHY: "👁️",
        Dimension.INTERACTION_DESIGN: "👆",
        Dimension.CONSISTENCY: "🔄",
        Dimension.ACCESSIBILITY: "♿",
        Dimension.MODERN_FEEL: "🚀",
    }

    DIMENSION_LABELS = {
        Dimension.COLOR_HARMONY: "Color Harmony",
        Dimension.TYPOGRAPHY: "Typography",
        Dimension.SPACING_LAYOUT: "Spacing & Layout",
        Dimension.VISUAL_HIERARCHY: "Visual Hierarchy",
        Dimension.INTERACTION_DESIGN: "Interaction Design",
        Dimension.CONSISTENCY: "Consistency",
        Dimension.ACCESSIBILITY: "Accessibility",
        Dimension.MODERN_FEEL: "Modern Feel",
    }

    @staticmethod
    def _score_bar(score: float, width: int = 20) -> str:
        """Generate a visual score bar."""
        filled = int(score / 100 * width)
        empty = width - filled
        if score >= 80:
            bar_char = "█"
        elif score >= 60:
            bar_char = "▓"
        elif score >= 40:
            bar_char = "▒"
        else:
            bar_char = "░"
        return bar_char * filled + "░" * empty

    @staticmethod
    def _grade_color(grade: str) -> str:
        """Get ANSI color code for grade."""
        colors = {
            "A": "\033[92m",  # Green
            "B": "\033[94m",  # Blue
            "C": "\033[93m",  # Yellow
            "D": "\033[91m",  # Red
            "F": "\033[91m",  # Red
        }
        return colors.get(grade, "\033[0m")

    def to_terminal(self, report: AestheticsReport, use_color: bool = True) -> str:
        """Format report for terminal output."""
        lines = []
        reset = "\033[0m" if use_color else ""

        # Header
        lines.append("")
        lines.append(f"{'═' * 60}")
        lines.append(f"  🎨 DesignPulse - Aesthetics Analysis Report")
        lines.append(f"{'═' * 60}")
        lines.append(f"  📄 File: {report.filename}")
        lines.append(f"  📊 Type: {report.file_type.upper()}")
        lines.append(f"  📏 Lines: {report.total_lines}")
        lines.append(f"  🕐 Analyzed: {report.analyzed_at}")
        lines.append(f"{'─' * 60}")

        # Overall Score
        grade = report.grade
        grade_color = self._grade_color(grade) if use_color else ""
        lines.append(f"")
        lines.append(f"  Overall Score: {grade_color}{report.overall_score}/100 (Grade: {grade}){reset}")
        lines.append(f"  {self._score_bar(report.overall_score)}")
        lines.append(f"")

        # Dimension Scores
        lines.append(f"  {'─' * 58}")
        lines.append(f"  📊 Dimension Breakdown")
        lines.append(f"  {'─' * 58}")
        for dim_name, dim_score in report.dimension_scores.items():
            icon = self.DIMENSION_ICONS.get(dim_score.dimension, "📊")
            label = self.DIMENSION_LABELS.get(dim_score.dimension, dim_name)
            lines.append(
                f"  {icon} {label:<22} {dim_score.score:>5.0f}/100 "
                f"({dim_score.grade}) {self._score_bar(dim_score.score, 12)}"
            )

        # Issues Summary
        lines.append(f"")
        lines.append(f"  {'─' * 58}")
        lines.append(f"  🐛 Issues Found: {report.issue_count} "
                      f"({report.critical_count} critical, "
                      f"{report.warning_count} warnings, "
                      f"{report.info_count} info)")
        lines.append(f"  {'─' * 58}")

        if report.all_issues:
            for i, issue in enumerate(report.all_issues, 1):
                icon = self.SEVERITY_ICONS.get(issue.severity, "⚪")
                label = self.SEVERITY_LABELS.get(issue.severity, "UNKNOWN")
                dim_icon = self.DIMENSION_ICONS.get(issue.dimension, "📊")
                lines.append(f"")
                lines.append(f"  {icon} [{label}] {issue.title}")
                lines.append(f"     {issue.description}")
                if issue.line_number:
                    lines.append(f"     📍 Line {issue.line_number}")
                if issue.code_snippet:
                    lines.append(f"     💻 {issue.code_snippet}")
                lines.append(f"     💡 {issue.suggestion}")
        else:
            lines.append(f"")
            lines.append(f"  🎉 No issues found! The code looks great!")

        # Positive Notes
        if report.positive_notes:
            lines.append(f"")
            lines.append(f"  {'─' * 58}")
            lines.append(f"  ✨ Positive Patterns Detected")
            lines.append(f"  {'─' * 58}")
            for note in report.positive_notes:
                lines.append(f"  {note}")

        lines.append(f"")
        lines.append(f"{'═' * 60}")
        lines.append(f"  Powered by DesignPulse-CLI v1.0.0")
        lines.append(f"{'═' * 60}")
        lines.append(f"")

        return "\n".join(lines)

    def to_markdown(self, report: AestheticsReport) -> str:
        """Export report as Markdown."""
        lines = []

        lines.append("# 🎨 DesignPulse Aesthetics Analysis Report\n")
        lines.append(f"**File:** `{report.filename}`  ")
        lines.append(f"**Type:** {report.file_type.upper()}  ")
        lines.append(f"**Lines:** {report.total_lines}  ")
        lines.append(f"**Analyzed:** {report.analyzed_at}\n")

        # Overall Score
        lines.append("## 📊 Overall Score\n")
        lines.append(f"**{report.overall_score}/100** (Grade: **{report.grade}**)\n")

        # Score visualization
        filled = int(report.overall_score / 100 * 20)
        bar = "█" * filled + "░" * (20 - filled)
        lines.append(f"`{bar}`\n")

        # Dimension Scores
        lines.append("## 📐 Dimension Breakdown\n")
        lines.append("| Dimension | Score | Grade | Visualization |")
        lines.append("|-----------|-------|-------|---------------|")
        for dim_name, dim_score in report.dimension_scores.items():
            icon = self.DIMENSION_ICONS.get(dim_score.dimension, "📊")
            label = self.DIMENSION_LABELS.get(dim_score.dimension, dim_name)
            bar = self._score_bar(dim_score.score, 12)
            lines.append(f"| {icon} {label} | {dim_score.score:.0f}/100 | {dim_score.grade} | `{bar}` |")

        lines.append("")

        # Issues
        lines.append(f"## 🐛 Issues ({report.issue_count} found)\n")

        if report.all_issues:
            # Group by severity
            for severity in [Severity.CRITICAL, Severity.ERROR, Severity.WARNING, Severity.INFO]:
                severity_issues = [i for i in report.all_issues if i.severity == severity]
                if not severity_issues:
                    continue

                icon = self.SEVERITY_ICONS.get(severity, "⚪")
                label = self.SEVERITY_LABELS.get(severity, "UNKNOWN")
                lines.append(f"### {icon} {label} ({len(severity_issues)})\n")

                for issue in severity_issues:
                    dim_label = self.DIMENSION_LABELS.get(issue.dimension, "")
                    lines.append(f"#### {issue.title}\n")
                    lines.append(f"- **Dimension:** {dim_label}")
                    lines.append(f"- **Description:** {issue.description}")
                    if issue.line_number:
                        lines.append(f"- **Location:** Line {issue.line_number}")
                    if issue.code_snippet:
                        lines.append(f"- **Code:** `{issue.code_snippet}`")
                    lines.append(f"- **💡 Suggestion:** {issue.suggestion}")
                    lines.append("")
        else:
            lines.append("🎉 No issues found! The code follows good design practices.\n")

        # Positive Notes
        if report.positive_notes:
            lines.append("## ✨ Positive Patterns\n")
            for note in report.positive_notes:
                lines.append(f"- {note}")
            lines.append("")

        lines.append("---")
        lines.append("*Generated by [DesignPulse-CLI](https://github.com/gitstq/DesignPulse-CLI) v1.0.0*\n")

        return "\n".join(lines)

    def to_json(self, report: AestheticsReport, indent: int = 2) -> str:
        """Export report as JSON."""
        data = {
            "filename": report.filename,
            "file_type": report.file_type,
            "overall_score": report.overall_score,
            "grade": report.grade,
            "total_lines": report.total_lines,
            "analyzed_at": report.analyzed_at,
            "issue_summary": {
                "total": report.issue_count,
                "critical": report.critical_count,
                "warning": report.warning_count,
                "info": report.info_count,
            },
            "dimensions": {},
            "issues": [],
            "positive_patterns": report.positive_notes,
        }

        for dim_name, dim_score in report.dimension_scores.items():
            data["dimensions"][dim_name] = {
                "score": dim_score.score,
                "grade": dim_score.grade,
                "issue_count": len(dim_score.issues),
            }

        for issue in report.all_issues:
            data["issues"].append({
                "severity": issue.severity.value,
                "dimension": issue.dimension.value,
                "title": issue.title,
                "description": issue.description,
                "line_number": issue.line_number,
                "code_snippet": issue.code_snippet,
                "suggestion": issue.suggestion,
                "category": issue.category,
            })

        return json.dumps(data, indent=indent, ensure_ascii=False)

    def to_html(self, report: AestheticsReport) -> str:
        """Export report as standalone HTML."""
        md_content = self.to_markdown(report)

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DesignPulse Report - {report.filename}</title>
    <style>
        :root {{
            --bg: #0f172a;
            --surface: #1e293b;
            --text: #f1f5f9;
            --text-muted: #94a3b8;
            --accent: #818cf8;
            --border: #334155;
            --success: #34d399;
            --warning: #fbbf24;
            --error: #f87171;
            --critical: #ef4444;
        }}
        body {{
            font-family: 'Inter', system-ui, -apple-system, sans-serif;
            background: var(--bg);
            color: var(--text);
            line-height: 1.6;
            max-width: 900px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        h1 {{ color: var(--accent); border-bottom: 2px solid var(--border); padding-bottom: 16px; }}
        h2 {{ color: var(--text); margin-top: 32px; }}
        h3 {{ color: var(--text-muted); }}
        h4 {{ color: var(--text); margin-bottom: 8px; }}
        table {{ width: 100%; border-collapse: collapse; margin: 16px 0; }}
        th, td {{ padding: 10px 16px; text-align: left; border-bottom: 1px solid var(--border); }}
        th {{ color: var(--text-muted); font-weight: 600; font-size: 14px; }}
        code {{ background: var(--surface); padding: 2px 8px; border-radius: 4px; font-size: 14px; }}
        hr {{ border: none; border-top: 1px solid var(--border); margin: 24px 0; }}
        a {{ color: var(--accent); text-decoration: none; }}
        a:hover {{ text-decoration: underline; }}
        ul {{ padding-left: 20px; }}
        li {{ margin: 6px 0; }}
        .grade {{ font-size: 48px; font-weight: 700; }}
        .grade-a {{ color: var(--success); }}
        .grade-b {{ color: var(--accent); }}
        .grade-c {{ color: var(--warning); }}
        .grade-d, .grade-f {{ color: var(--error); }}
    </style>
</head>
<body>
{self._markdown_to_simple_html(md_content)}
</body>
</html>"""
        return html

    def _markdown_to_simple_html(self, md: str) -> str:
        """Simple markdown to HTML converter (no external deps)."""
        import re

        html = md

        # Headers
        html = re.sub(r'^# (.+)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
        html = re.sub(r'^## (.+)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
        html = re.sub(r'^### (.+)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
        html = re.sub(r'^#### (.+)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)

        # Bold and italic
        html = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', html)
        html = re.sub(r'\*(.+?)\*', r'<em>\1</em>', html)

        # Inline code
        html = re.sub(r'`([^`]+)`', r'<code>\1</code>', html)

        # Horizontal rule
        html = re.sub(r'^---$', r'<hr>', html, flags=re.MULTILINE)

        # List items
        html = re.sub(r'^- (.+)$', r'<li>\1</li>', html, flags=re.MULTILINE)

        # Wrap consecutive li in ul
        html = re.sub(r'(<li>.*?</li>\n?)+', r'<ul>\g<0></ul>', html, flags=re.DOTALL)

        # Paragraphs (lines not already tagged)
        lines = html.split("\n")
        result = []
        in_paragraph = False
        for line in lines:
            stripped = line.strip()
            if not stripped:
                if in_paragraph:
                    result.append("</p>")
                    in_paragraph = False
                continue
            if stripped.startswith("<"):
                if in_paragraph:
                    result.append("</p>")
                    in_paragraph = False
                result.append(stripped)
            else:
                if not in_paragraph:
                    result.append("<p>")
                    in_paragraph = True
                result.append(stripped)
        if in_paragraph:
            result.append("</p>")

        return "\n".join(result)

    def export(self, report: AestheticsReport, format: str = "terminal",
               output_path: Optional[str] = None, use_color: bool = True) -> str:
        """Export report in specified format.

        Args:
            report: The aesthetics report to export
            format: Output format (terminal, markdown, json, html)
            output_path: Optional file path to save the report
            use_color: Whether to use ANSI colors (terminal only)

        Returns:
            The formatted report string
        """
        format = format.lower()

        if format == "terminal":
            content = self.to_terminal(report, use_color=use_color)
        elif format in ("markdown", "md"):
            content = self.to_markdown(report)
        elif format == "json":
            content = self.to_json(report)
        elif format == "html":
            content = self.to_html(report)
        else:
            raise ValueError(f"Unsupported format: {format}. Use: terminal, markdown, json, html")

        if output_path:
            os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(content)

        return content
