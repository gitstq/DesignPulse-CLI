"""
Frontend Code Aesthetics Analyzer Engine
Analyzes HTML/CSS/JSX/Vue/Svelte code for design quality issues.
Provides scoring across multiple dimensions and generates improvement suggestions.
"""

import re
import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple
from enum import Enum


class Severity(Enum):
    """Issue severity levels."""
    INFO = "info"
    WARNING = "warning"
    ERROR = "error"
    CRITICAL = "critical"


class Dimension(Enum):
    """Aesthetics analysis dimensions."""
    COLOR_HARMONY = "color_harmony"
    TYPOGRAPHY = "typography"
    SPACING_LAYOUT = "spacing_layout"
    VISUAL_HIERARCHY = "visual_hierarchy"
    INTERACTION_DESIGN = "interaction_design"
    CONSISTENCY = "consistency"
    ACCESSIBILITY = "accessibility"
    MODERN_FEEL = "modern_feel"


@dataclass
class AestheticsIssue:
    """A single aesthetics issue found in code."""
    dimension: Dimension
    severity: Severity
    title: str
    description: str
    line_number: Optional[int] = None
    code_snippet: Optional[str] = None
    suggestion: str = ""
    category: str = ""


@dataclass
class DimensionScore:
    """Score for a single aesthetics dimension."""
    dimension: Dimension
    score: float  # 0-100
    max_score: float = 100.0
    issues: List[AestheticsIssue] = field(default_factory=list)

    @property
    def grade(self) -> str:
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 60:
            return "D"
        return "F"


@dataclass
class AestheticsReport:
    """Complete aesthetics analysis report."""
    filename: str
    file_type: str
    overall_score: float = 0.0
    dimension_scores: Dict[str, DimensionScore] = field(default_factory=dict)
    all_issues: List[AestheticsIssue] = field(default_factory=list)
    positive_notes: List[str] = field(default_factory=list)
    total_lines: int = 0
    analyzed_at: str = ""

    @property
    def grade(self) -> str:
        if self.overall_score >= 90:
            return "A"
        elif self.overall_score >= 80:
            return "B"
        elif self.overall_score >= 70:
            return "C"
        elif self.overall_score >= 60:
            return "D"
        return "F"

    @property
    def issue_count(self) -> int:
        return len(self.all_issues)

    @property
    def critical_count(self) -> int:
        return sum(1 for i in self.all_issues if i.severity == Severity.CRITICAL)

    @property
    def warning_count(self) -> int:
        return sum(1 for i in self.all_issues if i.severity == Severity.WARNING)

    @property
    def info_count(self) -> int:
        return sum(1 for i in self.all_issues if i.severity == Severity.INFO)


class AestheticsAnalyzer:
    """
    Main aesthetics analysis engine.
    Analyzes frontend code for design quality across multiple dimensions.
    """

    # Common AI-generated code anti-patterns
    AI_ANTI_PATTERNS = {
        "default_blue": {
            "patterns": [
                r"#3B82F6", r"#3b82f6", r"blue-500",
                r"bg-blue", r"text-blue", r"border-blue",
                r"#2563eb", r"#1d4ed8",
            ],
            "title": "Default Tailwind Blue Detected",
            "description": "The default Tailwind CSS blue (#3B82F6) is the most overused color in AI-generated code. It signals generic, unconsidered design.",
            "suggestion": "Choose a distinctive primary color that reflects your brand. Consider indigo (#6366f1), violet (#7c3aed), teal (#14b8a6), or a custom brand color.",
            "severity": Severity.WARNING,
            "dimension": Dimension.COLOR_HARMONY,
        },
        "generic_gradient": {
            "patterns": [
                r"linear-gradient\(.*#667eea.*#764ba2",
                r"linear-gradient\(.*to right.*blue.*purple",
                r"bg-gradient-to-r from-blue",
                r"linear-gradient\(135deg",
            ],
            "title": "Generic AI Gradient Detected",
            "description": "Common AI-generated gradient patterns (blue→purple) are overused and lack originality.",
            "suggestion": "Create custom gradients with intentional color choices. Use subtle shifts within a single hue family, or pair complementary colors with care.",
            "severity": Severity.WARNING,
            "dimension": Dimension.COLOR_HARMONY,
        },
        "perfect_circles": {
            "patterns": [
                r"rounded-full",
                r"border-radius:\s*50%",
                r"border-radius:\s*9999px",
            ],
            "title": "Excessive Circle Elements",
            "description": "Overuse of border-radius: 50% / rounded-full makes designs look like generic AI output.",
            "suggestion": "Use rounded-full only for avatars and badges. For buttons and cards, use moderate radius (8-16px). Vary radius across elements for visual interest.",
            "severity": Severity.INFO,
            "dimension": Dimension.MODERN_FEEL,
        },
        "uniform_spacing": {
            "patterns": [
                r"(?:p|m|gap)-4\s+(?:p|m|gap)-4",
                r"padding:\s*16px.*padding:\s*16px",
                r"margin:\s*16px.*margin:\s*16px",
            ],
            "title": "Uniform Spacing Pattern",
            "description": "Using the same spacing value everywhere creates monotonous, unstructured layouts.",
            "suggestion": "Establish a spacing scale (4, 8, 12, 16, 24, 32, 48, 64) and use different values for different contexts. Sections need more space than components.",
            "severity": Severity.WARNING,
            "dimension": Dimension.SPACING_LAYOUT,
        },
        "shadow_abuse": {
            "patterns": [
                r"shadow-2xl",
                r"shadow-\[0_25px_50px",
                r"box-shadow:\s*0\s+25px",
            ],
            "title": "Excessive Shadow Intensity",
            "description": "Very heavy shadows look unrealistic and amateurish. They suggest AI-generated design without understanding of light physics.",
            "suggestion": "Use subtle, multi-layered shadows: combine a small offset shadow (0 1px 2px) with a larger blur shadow (0 4px 12px). Keep opacity low (4-10%).",
            "severity": Severity.WARNING,
            "dimension": Dimension.VISUAL_HIERARCHY,
        },
        "no_custom_fonts": {
            "patterns": [
                r"font-family:\s*['\"]?(?:system-ui|sans-serif|Arial|Helvetica)['\"]?\s*;?",
                r"class\s*=\s*['\"](?:font-sans|text-base)['\"]",
            ],
            "title": "System Font Only",
            "description": "Using only system fonts without any custom typography makes the design feel generic and unbranded.",
            "suggestion": "Import a distinctive font pairing: a display font for headings (e.g., Playfair Display, Space Grotesk, Sora) and a clean body font (e.g., Inter, DM Sans, Plus Jakarta Sans).",
            "severity": Severity.INFO,
            "dimension": Dimension.TYPOGRAPHY,
        },
        "no_hover_states": {
            "patterns": [
                r"<button[^>]*>(?:(?!hover).)*</button>",
                r"<a\s+[^>]*>(?:(?!hover).)*</a>",
            ],
            "title": "Missing Hover/Interactive States",
            "description": "Interactive elements without hover/focus states feel dead and unresponsive.",
            "suggestion": "Add subtle hover effects: slight background color shift, translate-y(-1px), or shadow enhancement. Add focus-visible outlines for accessibility.",
            "severity": Severity.WARNING,
            "dimension": Dimension.INTERACTION_DESIGN,
        },
        "magic_numbers": {
            "patterns": [
                r"(?:width|height|padding|margin|top|left|right|bottom):\s*\d{2,3}px",
                r"(?:w|h|min-w|max-w|min-h|max-h)-\[(?:\d{2,3})px\]",
            ],
            "title": "Magic Number Dimensions",
            "description": "Hardcoded pixel values without following a spacing scale lead to inconsistent, hard-to-maintain layouts.",
            "suggestion": "Use a consistent spacing scale (4, 8, 12, 16, 24, 32, 48, 64) and CSS custom properties. Avoid arbitrary pixel values.",
            "severity": Severity.INFO,
            "dimension": Dimension.SPACING_LAYOUT,
        },
        "no_transitions": {
            "patterns": [
                r"transition:\s*none",
                r"transition:\s*0s",
                r"transition-duration:\s*0",
            ],
            "title": "Zero Transition Duration",
            "description": "Explicitly disabling transitions creates jarring, unnatural state changes.",
            "suggestion": "Use smooth transitions (150-300ms) for all interactive state changes. Use cubic-bezier easing for natural feel.",
            "severity": Severity.INFO,
            "dimension": Dimension.INTERACTION_DESIGN,
        },
        "inconsistent_radius": {
            "patterns": [
                r"rounded(?:-\w+)?\s+rounded-(?:\w+)",
            ],
            "title": "Inconsistent Border Radius",
            "description": "Mixing different border-radius values without a clear system creates visual inconsistency.",
            "suggestion": "Define 2-3 border-radius tokens (sm: 4-6px, md: 8-12px, lg: 16-24px) and use them consistently throughout.",
            "severity": Severity.INFO,
            "dimension": Dimension.CONSISTENCY,
        },
        "centered_mono_layout": {
            "patterns": [
                r"flex\s+items-center\s+justify-center",
                r"text-center\s+w-full",
                r"mx-auto\s+text-center",
            ],
            "title": "Over-Centered Layout",
            "description": "Centering everything creates a boring, monotonous layout that AI tools default to.",
            "suggestion": "Vary alignment: left-align body text, use asymmetric layouts, create visual interest with offset elements. Center only hero sections and specific CTAs.",
            "severity": Severity.WARNING,
            "dimension": Dimension.SPACING_LAYOUT,
        },
        "card_clutter": {
            "patterns": [
                r"grid\s+grid-cols-[123]\s+gap-",
                r"grid\s+grid-cols-1\s+md:grid-cols-2\s+lg:grid-cols-3",
            ],
            "title": "Generic Card Grid Layout",
            "description": "The standard 3-column card grid is the most common AI-generated layout pattern.",
            "suggestion": "Break the grid: use varied card sizes, asymmetric layouts, featured/hero cards, or masonry-style arrangements for visual interest.",
            "severity": Severity.INFO,
            "dimension": Dimension.SPACING_LAYOUT,
        },
        "no_whitespace": {
            "patterns": [
                r"py-\[?0px?\]?|py-0|padding:\s*0",
                r"my-\[?0px?\]?|my-0|margin:\s*0",
            ],
            "title": "Zero Vertical Spacing",
            "description": "Elements with no vertical spacing feel cramped and unprofessional.",
            "suggestion": "Add consistent vertical rhythm: at least 16px between elements, 32-48px between sections. Use margin/padding intentionally.",
            "severity": Severity.WARNING,
            "dimension": Dimension.SPACING_LAYOUT,
        },
        "emoji_overuse": {
            "patterns": [
                r"[\u2600-\u27BF\uFE0F\u200D]",
            ],
            "title": "Excessive Emoji Usage",
            "description": "Overusing emojis in UI text is a common AI pattern that looks unprofessional.",
            "suggestion": "Use emojis sparingly — at most one per section heading. Prefer icons from a consistent icon set (Lucide, Heroicons, Phosphor).",
            "severity": Severity.INFO,
            "dimension": Dimension.MODERN_FEEL,
        },
        "hardcoded_colors": {
            "patterns": [
                r"#[0-9a-fA-F]{6}",
                r"rgb\(\d{1,3},\s*\d{1,3},\s*\d{1,3}\)",
            ],
            "title": "Hardcoded Color Values",
            "description": "Using raw hex/rgb colors instead of CSS variables makes theming impossible and creates inconsistency.",
            "suggestion": "Define colors as CSS custom properties (--color-primary, --color-accent, etc.) and reference them throughout. This enables easy theming and ensures consistency.",
            "severity": Severity.WARNING,
            "dimension": Dimension.CONSISTENCY,
        },
        "no_alt_text": {
            "patterns": [
                r"<img[^>]*(?!alt=)[^>]*>",
                r"<img[^>]*alt=['\"]?\s*['\"]?[^>]*>",
            ],
            "title": "Missing Alt Text on Images",
            "description": "Images without alt text are inaccessible to screen readers and hurt SEO.",
            "suggestion": "Always provide descriptive alt text: <img alt=\"Description of image content\">. For decorative images, use alt=\"\".",
            "severity": Severity.ERROR,
            "dimension": Dimension.ACCESSIBILITY,
        },
        "low_contrast": {
            "patterns": [
                r"color:\s*#[ddef]{6}",
                r"text-gray-[23]00",
                r"opacity-5[0-9]",
            ],
            "title": "Potential Low Contrast Text",
            "description": "Very light text colors may fail WCAG contrast requirements (4.5:1 for normal text).",
            "suggestion": "Ensure text contrast ratio is at least 4.5:1 against its background. Use tools like WebAIM Contrast Checker to verify.",
            "severity": Severity.ERROR,
            "dimension": Dimension.ACCESSIBILITY,
        },
    }

    def __init__(self):
        self.issues: List[AestheticsIssue] = []
        self.positive_notes: List[str] = []

    def detect_file_type(self, filepath: str) -> str:
        """Detect the type of frontend file."""
        ext = os.path.splitext(filepath)[1].lower()
        type_map = {
            ".html": "html",
            ".htm": "html",
            ".css": "css",
            ".jsx": "jsx",
            ".tsx": "tsx",
            ".vue": "vue",
            ".svelte": "svelte",
            ".scss": "scss",
            ".less": "less",
        }
        return type_map.get(ext, "unknown")

    def read_file(self, filepath: str) -> Tuple[str, List[str]]:
        """Read file and return content and lines."""
        try:
            with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
                content = f.read()
            lines = content.split("\n")
            return content, lines
        except (IOError, OSError) as e:
            raise FileNotFoundError(f"Cannot read file: {filepath} - {e}")

    def check_anti_patterns(self, content: str, lines: List[str]) -> List[AestheticsIssue]:
        """Check for AI-generated code anti-patterns."""
        found_issues = []

        for pattern_name, pattern_info in self.AI_ANTI_PATTERNS.items():
            for pattern_regex in pattern_info["patterns"]:
                for match in re.finditer(pattern_regex, content, re.IGNORECASE):
                    # Find line number
                    line_num = content[:match.start()].count("\n") + 1
                    line_content = lines[line_num - 1].strip() if line_num <= len(lines) else ""

                    issue = AestheticsIssue(
                        dimension=pattern_info["dimension"],
                        severity=pattern_info["severity"],
                        title=pattern_info["title"],
                        description=pattern_info["description"],
                        line_number=line_num,
                        code_snippet=line_content[:100],
                        suggestion=pattern_info["suggestion"],
                        category=pattern_name,
                    )
                    found_issues.append(issue)
                    break  # One issue per pattern name per file

        return found_issues

    def check_color_consistency(self, content: str, lines: List[str]) -> List[AestheticsIssue]:
        """Check for color usage consistency."""
        issues = []

        # Extract all hex colors
        hex_colors = re.findall(r"#[0-9a-fA-F]{3,8}", content)
        rgb_colors = re.findall(r"rgb\([^)]+\)", content)

        # Check for too many distinct colors
        unique_colors = set(c.lower() for c in hex_colors)
        if len(unique_colors) > 15:
            issues.append(AestheticsIssue(
                dimension=Dimension.COLOR_HARMONY,
                severity=Severity.WARNING,
                title="Too Many Distinct Colors",
                description=f"Found {len(unique_colors)} distinct colors. A cohesive design typically uses 5-8 colors max.",
                suggestion="Reduce your color palette. Define primary, secondary, accent, background, surface, text, and border colors. Reuse them consistently.",
            ))

        # Check for CSS variable usage
        has_css_vars = bool(re.search(r"--[\w-]+", content))
        if hex_colors and not has_css_vars:
            issues.append(AestheticsIssue(
                dimension=Dimension.CONSISTENCY,
                severity=Severity.WARNING,
                title="No CSS Custom Properties",
                description="Colors are hardcoded without CSS custom properties, making theming and consistency difficult.",
                suggestion="Define colors as CSS variables: :root { --color-primary: #...; --color-accent: #...; } and reference them with var(--color-primary).",
            ))

        return issues

    def check_typography(self, content: str, lines: List[str]) -> List[AestheticsIssue]:
        """Check typography quality."""
        issues = []

        # Check for font imports
        has_font_import = bool(
            re.search(r"@import.*font|@font-face|fonts\.googleapis|link.*font", content, re.IGNORECASE)
        )

        # Check for font-family declarations
        font_families = re.findall(r"font-family:\s*([^;}{]+)", content, re.IGNORECASE)

        if not has_font_import and not font_families:
            issues.append(AestheticsIssue(
                dimension=Dimension.TYPOGRAPHY,
                severity=Severity.WARNING,
                title="No Custom Typography",
                description="No custom fonts are imported or declared. The design relies entirely on system defaults.",
                suggestion="Import a distinctive font pairing. For headings, try Playfair Display, Space Grotesk, or Sora. For body text, use Inter, DM Sans, or Plus Jakarta Sans.",
            ))

        # Check for font-size consistency
        font_sizes = re.findall(r"(?:font-size:\s*)([^;}{]+)", content, re.IGNORECASE)
        tailwind_sizes = re.findall(r"text-(?:xs|sm|base|lg|xl|2xl|3xl|4xl|5xl)", content)

        if not font_sizes and not tailwind_sizes:
            issues.append(AestheticsIssue(
                dimension=Dimension.TYPOGRAPHY,
                severity=Severity.INFO,
                title="No Explicit Font Sizes",
                description="No font sizes are explicitly set, relying on browser defaults.",
                suggestion="Define a type scale with 3-4 sizes: heading (24-32px), subheading (18-20px), body (14-16px), small (12px).",
            ))

        return issues

    def check_spacing(self, content: str, lines: List[str]) -> List[AestheticsIssue]:
        """Check spacing and layout quality."""
        issues = []

        # Check for CSS custom properties for spacing
        has_spacing_vars = bool(re.search(r"--spacing|--gap|--padding|--margin", content))

        # Check for responsive design
        has_responsive = bool(
            re.search(r"@media|sm:|md:|lg:|xl:|breakpoint|min-width|max-width", content, re.IGNORECASE)
        )

        if not has_responsive:
            issues.append(AestheticsIssue(
                dimension=Dimension.SPACING_LAYOUT,
                severity=Severity.ERROR,
                title="No Responsive Design",
                description="No responsive breakpoints or media queries detected. The layout may break on different screen sizes.",
                suggestion="Add responsive design with at least 2 breakpoints: tablet (768px) and desktop (1024px). Use CSS Grid/Flexbox with responsive modifiers.",
                category="no_responsive",
            ))

        # Check for max-width on content containers
        has_max_width = bool(re.search(r"max-width|container|max-w-", content, re.IGNORECASE))
        if not has_max_width:
            issues.append(AestheticsIssue(
                dimension=Dimension.SPACING_LAYOUT,
                severity=Severity.INFO,
                title="No Content Width Constraint",
                description="No max-width constraints found. Content may stretch uncomfortably wide on large screens.",
                suggestion="Add max-width: 1200px (or similar) to content containers. For text-heavy pages, consider max-width: 720px for readability.",
            ))

        return issues

    def check_interactions(self, content: str, lines: List[str]) -> List[AestheticsIssue]:
        """Check interaction design quality."""
        issues = []

        # Check for transition declarations
        has_transitions = bool(re.search(r"transition[^-]|transition:|transition-|duration-", content, re.IGNORECASE))

        if not has_transitions:
            issues.append(AestheticsIssue(
                dimension=Dimension.INTERACTION_DESIGN,
                severity=Severity.WARNING,
                title="No Transition Effects",
                description="No CSS transitions found. State changes will be abrupt and jarring.",
                suggestion="Add transitions to interactive elements: transition: all 200ms cubic-bezier(0.4, 0, 0.2, 1). Focus on background-color, transform, box-shadow, and opacity.",
            ))

        # Check for hover states
        has_hover = bool(re.search(r":hover|hover:|onMouseEnter|onmouseover", content, re.IGNORECASE))
        if not has_hover:
            issues.append(AestheticsIssue(
                dimension=Dimension.INTERACTION_DESIGN,
                severity=Severity.INFO,
                title="No Hover States",
                description="No hover effects detected on interactive elements.",
                suggestion="Add subtle hover effects: background color shift, slight translateY(-1px), or shadow enhancement. Keep it subtle and consistent.",
            ))

        # Check for focus states (accessibility)
        has_focus = bool(re.search(r":focus|focus-visible|focus:|focus-within", content, re.IGNORECASE))
        if not has_focus:
            issues.append(AestheticsIssue(
                dimension=Dimension.ACCESSIBILITY,
                severity=Severity.ERROR,
                title="No Focus States",
                description="No focus styles detected. Keyboard users cannot see which element is focused.",
                suggestion="Add focus-visible styles: outline: 2px solid var(--color-accent); outline-offset: 2px. This is critical for keyboard accessibility.",
            ))

        return issues

    def check_positive_patterns(self, content: str) -> List[str]:
        """Detect positive design patterns worth highlighting."""
        positives = []

        # CSS custom properties
        if re.search(r":root\s*{[^}]*--[\w-]+", content):
            positives.append("✅ Uses CSS custom properties for design tokens")

        # Responsive design
        if re.search(r"@media|breakpoints", content, re.IGNORECASE):
            positives.append("✅ Implements responsive design with breakpoints")

        # Semantic HTML
        if re.search(r"<(header|main|nav|section|article|aside|footer)", content, re.IGNORECASE):
            positives.append("✅ Uses semantic HTML elements")

        # Accessibility attributes
        if re.search(r"aria-|role=", content, re.IGNORECASE):
            positives.append("✅ Includes ARIA accessibility attributes")

        # Animation with reduced motion
        if re.search(r"prefers-reduced-motion|reduced-motion", content, re.IGNORECASE):
            positives.append("✅ Respects prefers-reduced-motion for accessibility")

        # CSS Grid or Flexbox
        if re.search(r"display:\s*(grid|flex)", content, re.IGNORECASE):
            positives.append("✅ Uses modern CSS layout (Grid/Flexbox)")

        # Custom fonts
        if re.search(r"@import.*font|@font-face|fonts\.googleapis", content, re.IGNORECASE):
            positives.append("✅ Imports custom typography")

        # Consistent transitions
        if re.search(r"transition.*cubic-bezier", content, re.IGNORECASE):
            positives.append("✅ Uses custom easing curves for natural motion")

        # Dark mode support
        if re.search(r"dark:|prefers-color-scheme|data-theme.*dark", content, re.IGNORECASE):
            positives.append("✅ Supports dark mode / theme switching")

        # Container queries
        if re.search(r"container-type|@container", content, re.IGNORECASE):
            positives.append("✅ Uses modern container queries")

        return positives

    def calculate_dimension_scores(self, issues: List[AestheticsIssue]) -> Dict[str, DimensionScore]:
        """Calculate scores for each dimension based on found issues."""
        dimension_weights = {
            Dimension.COLOR_HARMONY: 20,
            Dimension.TYPOGRAPHY: 15,
            Dimension.SPACING_LAYOUT: 20,
            Dimension.VISUAL_HIERARCHY: 15,
            Dimension.INTERACTION_DESIGN: 15,
            Dimension.CONSISTENCY: 10,
            Dimension.ACCESSIBILITY: 15,
            Dimension.MODERN_FEEL: 10,
        }

        severity_penalties = {
            Severity.CRITICAL: 25,
            Severity.ERROR: 18,
            Severity.WARNING: 10,
            Severity.INFO: 4,
        }

        scores = {}
        for dim, weight in dimension_weights.items():
            dim_issues = [i for i in issues if i.dimension == dim]
            penalty = sum(severity_penalties[i.severity] for i in dim_issues)
            score = max(0, 100 - penalty)
            scores[dim.value] = DimensionScore(
                dimension=dim,
                score=float(score),
                issues=dim_issues,
            )

        return scores

    def analyze_file(self, filepath: str) -> AestheticsReport:
        """Perform full aesthetics analysis on a file."""
        from datetime import datetime

        file_type = self.detect_file_type(filepath)
        content, lines = self.read_file(filepath)

        report = AestheticsReport(
            filename=os.path.basename(filepath),
            file_type=file_type,
            total_lines=len(lines),
            analyzed_at=datetime.now().isoformat(),
        )

        # Run all checks
        all_issues = []

        # Anti-pattern detection
        all_issues.extend(self.check_anti_patterns(content, lines))

        # Color consistency
        all_issues.extend(self.check_color_consistency(content, lines))

        # Typography
        all_issues.extend(self.check_typography(content, lines))

        # Spacing & Layout
        all_issues.extend(self.check_spacing(content, lines))

        # Interactions
        all_issues.extend(self.check_interactions(content, lines))

        # Positive patterns
        report.positive_notes = self.check_positive_patterns(content)

        # Deduplicate issues by title (not category, to allow same-category different checks)
        seen_titles = set()
        unique_issues = []
        for issue in all_issues:
            if issue.title not in seen_titles:
                seen_titles.add(issue.title)
                unique_issues.append(issue)

        report.all_issues = unique_issues

        # Calculate dimension scores
        report.dimension_scores = self.calculate_dimension_scores(unique_issues)

        # Calculate overall score (weighted average)
        if report.dimension_scores:
            total_weight = 0
            weighted_sum = 0
            for dim_name, dim_score in report.dimension_scores.items():
                w = {
                    "color_harmony": 20, "typography": 15, "spacing_layout": 20,
                    "visual_hierarchy": 15, "interaction_design": 15, "consistency": 10,
                    "accessibility": 15, "modern_feel": 10,
                }.get(dim_name, 10)
                weighted_sum += dim_score.score * w
                total_weight += w
            report.overall_score = round(weighted_sum / total_weight, 1) if total_weight > 0 else 100.0

        return report

    def analyze_string(self, content: str, filename: str = "inline") -> AestheticsReport:
        """Analyze code from a string instead of a file."""
        from datetime import datetime

        lines = content.split("\n")

        report = AestheticsReport(
            filename=filename,
            file_type="inline",
            total_lines=len(lines),
            analyzed_at=datetime.now().isoformat(),
        )

        all_issues = []
        all_issues.extend(self.check_anti_patterns(content, lines))
        all_issues.extend(self.check_color_consistency(content, lines))
        all_issues.extend(self.check_typography(content, lines))
        all_issues.extend(self.check_spacing(content, lines))
        all_issues.extend(self.check_interactions(content, lines))

        report.positive_notes = self.check_positive_patterns(content)

        seen_titles = set()
        unique_issues = []
        for issue in all_issues:
            if issue.title not in seen_titles:
                seen_titles.add(issue.title)
                unique_issues.append(issue)

        report.all_issues = unique_issues
        report.dimension_scores = self.calculate_dimension_scores(unique_issues)

        if report.dimension_scores:
            total_weight = 0
            weighted_sum = 0
            for dim_name, dim_score in report.dimension_scores.items():
                w = {
                    "color_harmony": 20, "typography": 15, "spacing_layout": 20,
                    "visual_hierarchy": 15, "interaction_design": 15, "consistency": 10,
                    "accessibility": 15, "modern_feel": 10,
                }.get(dim_name, 10)
                weighted_sum += dim_score.score * w
                total_weight += w
            report.overall_score = round(weighted_sum / total_weight, 1) if total_weight > 0 else 100.0

        return report
