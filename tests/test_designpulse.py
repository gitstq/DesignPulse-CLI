"""
Unit tests for DesignPulse-CLI
Zero-dependency test suite using only Python standard library.
"""

import sys
import os
import unittest

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from designpulse.core.analyzer import (
    AestheticsAnalyzer,
    AestheticsReport,
    Severity,
    Dimension,
)
from designpulse.core.exporter import ReportExporter
from designpulse.styles.presets import (
    get_style,
    list_styles,
    get_style_names,
    ALL_STYLES,
    MINIMALIST,
    BRUTALIST,
    PREMIUM,
)


class TestAnalyzer(unittest.TestCase):
    """Test the aesthetics analyzer."""

    def setUp(self):
        self.analyzer = AestheticsAnalyzer()

    def test_detect_file_type_html(self):
        self.assertEqual(self.analyzer.detect_file_type("index.html"), "html")
        self.assertEqual(self.analyzer.detect_file_type("page.htm"), "html")

    def test_detect_file_type_css(self):
        self.assertEqual(self.analyzer.detect_file_type("style.css"), "css")

    def test_detect_file_type_jsx(self):
        self.assertEqual(self.analyzer.detect_file_type("App.jsx"), "jsx")

    def test_detect_file_type_vue(self):
        self.assertEqual(self.analyzer.detect_file_type("Comp.vue"), "vue")

    def test_detect_file_type_unknown(self):
        self.assertEqual(self.analyzer.detect_file_type("script.py"), "unknown")

    def test_analyze_perfect_code(self):
        """Test analysis of well-designed code."""
        good_code = """
        <html>
        <head>
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap" rel="stylesheet">
            <style>
                :root {
                    --color-primary: #1a1a2e;
                    --color-accent: #e94560;
                    --color-bg: #ffffff;
                    --color-surface: #f8f9fa;
                    --color-text: #212529;
                    --color-border: #dee2e6;
                    --radius-sm: 4px;
                    --radius-md: 8px;
                    --transition: 200ms cubic-bezier(0.4, 0, 0.2, 1);
                }
                body {
                    font-family: 'Inter', system-ui, sans-serif;
                    color: var(--color-text);
                    background: var(--color-bg);
                    line-height: 1.6;
                }
                .card {
                    background: var(--color-surface);
                    border-radius: var(--radius-md);
                    padding: 24px 32px;
                    transition: transform var(--transition), box-shadow var(--transition);
                }
                .card:hover {
                    transform: translateY(-2px);
                    box-shadow: 0 4px 12px rgba(0,0,0,0.08);
                }
                .btn:focus-visible {
                    outline: 2px solid var(--color-accent);
                    outline-offset: 2px;
                }
                @media (min-width: 768px) {
                    .container { max-width: 720px; }
                }
            </style>
        </head>
        <body>
            <header>
                <h1>Welcome</h1>
            </header>
            <main>
                <section>
                    <img src="photo.jpg" alt="Description of the photo">
                </section>
            </main>
            <footer>
                <p>© 2026</p>
            </footer>
        </body>
        </html>
        """
        report = self.analyzer.analyze_string(good_code, "good.html")
        self.assertIsInstance(report, AestheticsReport)
        self.assertGreaterEqual(report.overall_score, 60)
        self.assertTrue(any("CSS custom properties" in n for n in report.positive_notes))

    def test_analyze_bad_code(self):
        """Test analysis of poorly-designed AI code."""
        bad_code = """
        <html>
        <head>
            <style>
                body { font-family: system-ui, sans-serif; }
                .card {
                    background: #3B82F6;
                    border-radius: 50%;
                    box-shadow: 0 25px 50px rgba(0,0,0,0.25);
                    padding: 16px;
                }
                .btn {
                    background: #3B82F6;
                    border-radius: 50%;
                    color: white;
                    padding: 16px;
                }
                .grid {
                    display: grid;
                    grid-template-columns: repeat(3, 1fr);
                    gap: 16px;
                    text-align: center;
                }
                .badge { background: #3B82F6; border-radius: 50%; }
                .avatar { border-radius: 50%; }
                .icon { border-radius: 50%; }
                .tag { border-radius: 50%; }
                .notification { background: #3B82F6; border-radius: 50%; }
            </style>
        </head>
        <body>
            <div class="grid">
                <div class="card">
                    <img src="photo.jpg">
                </div>
            </div>
        </body>
        </html>
        """
        report = self.analyzer.analyze_string(bad_code, "bad.html")
        self.assertIsInstance(report, AestheticsReport)
        self.assertLessEqual(report.overall_score, 85)
        self.assertGreater(report.issue_count, 0)

    def test_detect_default_blue(self):
        """Test detection of default Tailwind blue."""
        code = "background: #3B82F6;"
        report = self.analyzer.analyze_string(code, "test.css")
        self.assertTrue(any("Default Tailwind Blue" in i.title for i in report.all_issues))

    def test_detect_generic_gradient(self):
        """Test detection of generic AI gradients."""
        code = "background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);"
        report = self.analyzer.analyze_string(code, "test.css")
        self.assertTrue(any("Generic AI Gradient" in i.title for i in report.all_issues))

    def test_detect_missing_alt_text(self):
        """Test detection of missing alt text."""
        code = '<img src="photo.jpg">'
        report = self.analyzer.analyze_string(code, "test.html")
        self.assertTrue(any("Missing Alt Text" in i.title for i in report.all_issues))

    def test_detect_no_focus_states(self):
        """Test detection of missing focus states."""
        code = '<button class="btn">Click</button><a href="#">Link</a>'
        report = self.analyzer.analyze_string(code, "test.html")
        self.assertTrue(any("No Focus States" in i.title for i in report.all_issues))

    def test_detect_no_responsive(self):
        """Test detection of missing responsive design."""
        code = ".container { width: 100%; padding: 16px; }"
        report = self.analyzer.analyze_string(code, "test.css")
        self.assertTrue(any("No Responsive Design" in i.title for i in report.all_issues))

    def test_report_grade_calculation(self):
        """Test grade calculation."""
        report = AestheticsReport(filename="test.html", file_type="html")
        report.overall_score = 95
        self.assertEqual(report.grade, "A")
        report.overall_score = 85
        self.assertEqual(report.grade, "B")
        report.overall_score = 75
        self.assertEqual(report.grade, "C")
        report.overall_score = 65
        self.assertEqual(report.grade, "D")
        report.overall_score = 45
        self.assertEqual(report.grade, "F")


class TestExporter(unittest.TestCase):
    """Test the report exporter."""

    def setUp(self):
        self.analyzer = AestheticsAnalyzer()
        self.exporter = ReportExporter()

    def test_terminal_export(self):
        code = "background: #3B82F6; border-radius: 50%;"
        report = self.analyzer.analyze_string(code, "test.css")
        output = self.exporter.to_terminal(report, use_color=False)
        self.assertIn("DesignPulse", output)
        self.assertIn("test.css", output)
        self.assertIn("Default Tailwind Blue", output)

    def test_markdown_export(self):
        code = "background: #3B82F6;"
        report = self.analyzer.analyze_string(code, "test.css")
        output = self.exporter.to_markdown(report)
        self.assertIn("# 🎨 DesignPulse", output)
        self.assertIn("## 📊 Overall Score", output)
        self.assertIn("Default Tailwind Blue", output)

    def test_json_export(self):
        code = "background: #3B82F6;"
        report = self.analyzer.analyze_string(code, "test.css")
        output = self.exporter.to_json(report)
        import json
        data = json.loads(output)
        self.assertEqual(data["filename"], "test.css")
        self.assertIn("issues", data)
        self.assertIn("dimensions", data)
        self.assertGreater(len(data["issues"]), 0)

    def test_html_export(self):
        code = "background: #3B82F6;"
        report = self.analyzer.analyze_string(code, "test.css")
        output = self.exporter.to_html(report)
        self.assertIn("<!DOCTYPE html>", output)
        self.assertIn("DesignPulse", output)


class TestStyles(unittest.TestCase):
    """Test design style presets."""

    def test_get_style(self):
        style = get_style("minimalist")
        self.assertIsNotNone(style)
        self.assertEqual(style.name, "minimalist")
        self.assertEqual(style.emoji, "✨")

    def test_get_style_case_insensitive(self):
        style = get_style("MINIMALIST")
        self.assertIsNotNone(style)

    def test_get_style_not_found(self):
        style = get_style("nonexistent")
        self.assertIsNone(style)

    def test_list_styles(self):
        styles = list_styles()
        self.assertGreaterEqual(len(styles), 6)

    def test_get_style_names(self):
        names = get_style_names()
        self.assertIn("minimalist", names)
        self.assertIn("brutalist", names)
        self.assertIn("premium", names)
        self.assertIn("neomorphism", names)
        self.assertIn("glassmorphism", names)
        self.assertIn("warm-earth", names)

    def test_style_has_required_fields(self):
        for style in list_styles():
            self.assertTrue(style.name)
            self.assertTrue(style.display_name)
            self.assertTrue(style.description)
            self.assertTrue(style.emoji)
            self.assertIsNotNone(style.color_palette)
            self.assertIsNotNone(style.typography)
            self.assertIsNotNone(style.spacing)
            self.assertIsNotNone(style.animation)
            self.assertGreater(len(style.layout_patterns), 0)
            self.assertGreater(len(style.anti_patterns), 0)
            self.assertGreater(len(style.css_custom_properties), 0)
            self.assertGreater(len(style.tips), 0)

    def test_minimalist_style(self):
        self.assertEqual(MINIMALIST.color_palette.accent, "#e94560")
        self.assertEqual(MINIMALIST.spacing.base_unit, 8)

    def test_brutalist_style(self):
        self.assertEqual(BRUTALIST.color_palette.accent, "#ff0000")
        self.assertIn("monospace", BRUTALIST.typography.heading_font.lower())

    def test_premium_style(self):
        self.assertEqual(PREMIUM.color_palette.accent, "#7c3aed")
        self.assertIn("serif", PREMIUM.typography.heading_font.lower())


class TestIntegration(unittest.TestCase):
    """Integration tests."""

    def test_full_analysis_pipeline(self):
        """Test the complete analysis pipeline."""
        code = """
        <html>
        <head>
            <style>
                :root { --primary: #3B82F6; --accent: #3B82F6; }
                body { font-family: system-ui; }
                .card { border-radius: 50%; box-shadow: 0 25px 50px rgba(0,0,0,0.5); }
                .btn { background: #3B82F6; border-radius: 50%; }
                .badge { border-radius: 50%; }
                .grid { display: grid; grid-template-columns: repeat(3, 1fr); text-align: center; gap: 16px; }
            </style>
        </head>
        <body>
            <div class="grid">
                <div class="card"><img src="x.jpg"></div>
            </div>
        </body>
        </html>
        """
        analyzer = AestheticsAnalyzer()
        exporter = ReportExporter()

        report = analyzer.analyze_string(code, "integration_test.html")

        # Verify report structure
        self.assertIsInstance(report, AestheticsReport)
        self.assertGreater(report.total_lines, 0)
        self.assertGreater(len(report.dimension_scores), 0)
        self.assertGreater(report.issue_count, 0)

        # Verify all export formats work
        terminal = exporter.to_terminal(report, use_color=False)
        self.assertIn("DesignPulse", terminal)

        markdown = exporter.to_markdown(report)
        self.assertIn("# 🎨", markdown)

        json_output = exporter.to_json(report)
        import json
        data = json.loads(json_output)
        self.assertIn("overall_score", data)

        html_output = exporter.to_html(report)
        self.assertIn("<!DOCTYPE html>", html_output)


if __name__ == "__main__":
    print("=" * 60)
    print("  🎨 DesignPulse-CLI Test Suite")
    print("=" * 60)
    print()
    unittest.main(verbosity=2)
