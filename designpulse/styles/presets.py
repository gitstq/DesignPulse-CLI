"""
Design Style Templates Library
Built-in design style presets for aesthetics analysis and suggestions.
Each style defines color palettes, typography rules, spacing systems,
layout patterns, and animation preferences.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class ColorPalette:
    """Color palette definition for a design style."""
    name: str
    primary: str
    secondary: str
    accent: str
    background: str
    surface: str
    text_primary: str
    text_secondary: str
    success: str
    warning: str
    error: str
    border: str


@dataclass
class TypographyRules:
    """Typography rules for a design style."""
    heading_font: str
    body_font: str
    mono_font: str
    heading_weight: str
    body_weight: str
    line_height_heading: float
    line_height_body: float
    letter_spacing_heading: str
    letter_spacing_body: str
    scale_ratio: float


@dataclass
class SpacingSystem:
    """Spacing system definition."""
    base_unit: int
    scale: List[int]
    padding_standard: str
    margin_standard: str
    gap_standard: str


@dataclass
class AnimationRules:
    """Animation and motion rules."""
    transition_duration: str
    easing_function: str
    hover_scale: str
    fade_duration: str
    prefers_reduced_motion: bool


@dataclass
class DesignStyle:
    """Complete design style template."""
    name: str
    display_name: str
    description: str
    emoji: str
    color_palette: ColorPalette
    typography: TypographyRules
    spacing: SpacingSystem
    animation: AnimationRules
    layout_patterns: List[str] = field(default_factory=list)
    anti_patterns: List[str] = field(default_factory=list)
    css_custom_properties: Dict[str, str] = field(default_factory=dict)
    tips: List[str] = field(default_factory=list)


# ============================================================
# Built-in Design Style Presets
# ============================================================

MINIMALIST = DesignStyle(
    name="minimalist",
    display_name="Minimalist / 极简主义",
    description="Clean, whitespace-driven design with purposeful restraint. Every element serves a function.",
    emoji="✨",
    color_palette=ColorPalette(
        name="Minimalist Monochrome",
        primary="#1a1a2e",
        secondary="#16213e",
        accent="#e94560",
        background="#ffffff",
        surface="#f8f9fa",
        text_primary="#212529",
        text_secondary="#6c757d",
        success="#28a745",
        warning="#ffc107",
        error="#dc3545",
        border="#dee2e6"
    ),
    typography=TypographyRules(
        heading_font="'Inter', 'SF Pro Display', system-ui, sans-serif",
        body_font="'Inter', 'SF Pro Text', system-ui, sans-serif",
        mono_font="'JetBrains Mono', 'Fira Code', monospace",
        heading_weight="600",
        body_weight="400",
        line_height_heading=1.2,
        line_height_body=1.6,
        letter_spacing_heading="-0.02em",
        letter_spacing_body="0",
        scale_ratio=1.25
    ),
    spacing=SpacingSystem(
        base_unit=8,
        scale=[4, 8, 12, 16, 24, 32, 48, 64, 96],
        padding_standard="16px 24px",
        margin_standard="24px 0",
        gap_standard="16px"
    ),
    animation=AnimationRules(
        transition_duration="200ms",
        easing_function="cubic-bezier(0.4, 0, 0.2, 1)",
        hover_scale="1.02",
        fade_duration="300ms",
        prefers_reduced_motion=True
    ),
    layout_patterns=[
        "Single-column centered layout (max-width: 720px)",
        "Generous whitespace between sections (≥64px)",
        "Clear visual hierarchy with 2-3 font sizes only",
        "Subtle borders (1px, light gray) for separation",
        "Floating labels or minimal form styling"
    ],
    anti_patterns=[
        "Multiple competing accent colors",
        "Heavy drop shadows or 3D effects",
        "Gradient backgrounds on content areas",
        "Decorative icons without function",
        "Border-radius > 8px on cards"
    ],
    css_custom_properties={
        "--color-primary": "#1a1a2e",
        "--color-accent": "#e94560",
        "--color-bg": "#ffffff",
        "--color-surface": "#f8f9fa",
        "--color-text": "#212529",
        "--color-text-muted": "#6c757d",
        "--color-border": "#dee2e6",
        "--font-heading": "'Inter', system-ui, sans-serif",
        "--font-body": "'Inter', system-ui, sans-serif",
        "--spacing-xs": "4px",
        "--spacing-sm": "8px",
        "--spacing-md": "16px",
        "--spacing-lg": "24px",
        "--spacing-xl": "48px",
        "--radius-sm": "4px",
        "--radius-md": "8px",
        "--shadow-sm": "0 1px 2px rgba(0,0,0,0.05)",
        "--shadow-md": "0 4px 6px rgba(0,0,0,0.07)",
        "--transition": "200ms cubic-bezier(0.4, 0, 0.2, 1)"
    },
    tips=[
        "Use a single accent color sparingly — only for CTAs and key interactive elements",
        "Let whitespace do the heavy lifting for visual structure",
        "Limit font sizes to 3 levels: heading (24-32px), subheading (18-20px), body (14-16px)",
        "Avoid colored backgrounds on content sections — use white/gray only",
        "Keep border-radius consistent: 4px for small elements, 8px for cards"
    ]
)

BRUTALIST = DesignStyle(
    name="brutalist",
    display_name="Brutalist / 粗野主义",
    description="Raw, bold, unapologetic design that challenges conventions. Monospace fonts, stark contrasts, visible structure.",
    emoji="🔨",
    color_palette=ColorPalette(
        name="Brutalist High Contrast",
        primary="#000000",
        secondary="#333333",
        accent="#ff0000",
        background="#f0f0f0",
        surface="#ffffff",
        text_primary="#000000",
        text_secondary="#555555",
        success="#00cc00",
        warning="#ffcc00",
        error="#ff0000",
        border="#000000"
    ),
    typography=TypographyRules(
        heading_font="'Space Mono', 'IBM Plex Mono', monospace",
        body_font="'Space Mono', 'IBM Plex Mono', monospace",
        mono_font="'Space Mono', 'IBM Plex Mono', monospace",
        heading_weight="700",
        body_weight="400",
        line_height_heading=1.1,
        line_height_body=1.5,
        letter_spacing_heading="0.05em",
        letter_spacing_body="0",
        scale_ratio=1.333
    ),
    spacing=SpacingSystem(
        base_unit=8,
        scale=[8, 16, 24, 32, 48, 64, 96, 128],
        padding_standard="24px 32px",
        margin_standard="32px 0",
        gap_standard="24px"
    ),
    animation=AnimationRules(
        transition_duration="100ms",
        easing_function="steps(4)",
        hover_scale="1.05",
        fade_duration="150ms",
        prefers_reduced_motion=True
    ),
    layout_patterns=[
        "Asymmetric grid layouts with visible borders",
        "Oversized typography as a design element",
        "Thick black borders (2-4px)",
        "Visible grid structure and raw HTML feel",
        "High contrast hover states with color inversion"
    ],
    anti_patterns=[
        "Soft shadows or blur effects",
        "Rounded corners",
        "Gradient backgrounds",
        "Subtle transitions",
        "Pastel or muted color palettes"
    ],
    css_custom_properties={
        "--color-primary": "#000000",
        "--color-accent": "#ff0000",
        "--color-bg": "#f0f0f0",
        "--color-surface": "#ffffff",
        "--color-text": "#000000",
        "--color-border": "#000000",
        "--border-width": "3px",
        "--font-main": "'Space Mono', monospace",
        "--spacing-unit": "8px",
        "--transition": "100ms steps(4)"
    },
    tips=[
        "Use thick black borders (2-4px) to define structure",
        "Monospace fonts throughout — no sans-serif",
        "High contrast: black on white, red accents only",
        "Embrace asymmetry and visible grid structure",
        "Make interactions feel mechanical — use step() easing"
    ]
)

PREMIUM = DesignStyle(
    name="premium",
    display_name="Premium / 高端视觉",
    description="Luxury-inspired design with rich depth, refined typography, and sophisticated color harmony. Think Apple-meets-Bloomberg.",
    emoji="💎",
    color_palette=ColorPalette(
        name="Premium Dark Sophistication",
        primary="#0f0f23",
        secondary="#1a1a3e",
        accent="#7c3aed",
        background="#fafafa",
        surface="#ffffff",
        text_primary="#111827",
        text_secondary="#6b7280",
        success="#059669",
        warning="#d97706",
        error="#dc2626",
        border="#e5e7eb"
    ),
    typography=TypographyRules(
        heading_font="'Playfair Display', 'DM Serif Display', Georgia, serif",
        body_font="'DM Sans', 'Plus Jakarta Sans', system-ui, sans-serif",
        mono_font="'JetBrains Mono', 'SF Mono', monospace",
        heading_weight="700",
        body_weight="400",
        line_height_heading=1.15,
        line_height_body=1.7,
        letter_spacing_heading="-0.01em",
        letter_spacing_body="0.01em",
        scale_ratio=1.333
    ),
    spacing=SpacingSystem(
        base_unit=8,
        scale=[4, 8, 16, 24, 32, 48, 64, 80, 120],
        padding_standard="32px 40px",
        margin_standard="48px 0",
        gap_standard="24px"
    ),
    animation=AnimationRules(
        transition_duration="300ms",
        easing_function="cubic-bezier(0.16, 1, 0.3, 1)",
        hover_scale="1.01",
        fade_duration="500ms",
        prefers_reduced_motion=True
    ),
    layout_patterns=[
        "Generous padding (≥32px) creating breathing room",
        "Subtle multi-layered shadows for depth",
        "Serif headings + sans-serif body for contrast",
        "Refined color palette with purple/violet accents",
        "Micro-interactions on hover (translate, shadow shift)"
    ],
    anti_patterns=[
        "Flat design without any depth",
        "Default blue (#3B82F6) as primary color",
        "System fonts throughout",
        "Uniform border-radius",
        "Lack of whitespace"
    ],
    css_custom_properties={
        "--color-primary": "#0f0f23",
        "--color-accent": "#7c3aed",
        "--color-bg": "#fafafa",
        "--color-surface": "#ffffff",
        "--color-text": "#111827",
        "--color-text-muted": "#6b7280",
        "--color-border": "#e5e7eb",
        "--font-heading": "'Playfair Display', Georgia, serif",
        "--font-body": "'DM Sans', system-ui, sans-serif",
        "--shadow-sm": "0 1px 2px rgba(0,0,0,0.04)",
        "--shadow-md": "0 4px 12px rgba(0,0,0,0.06)",
        "--shadow-lg": "0 12px 40px rgba(0,0,0,0.08)",
        "--shadow-xl": "0 20px 60px rgba(0,0,0,0.1)",
        "--radius-sm": "6px",
        "--radius-md": "12px",
        "--radius-lg": "16px",
        "--transition": "300ms cubic-bezier(0.16, 1, 0.3, 1)"
    },
    tips=[
        "Use serif fonts for headings to create instant premium feel",
        "Layer shadows: combine offset + blur + spread for realistic depth",
        "Purple/violet accents convey luxury — avoid default blue",
        "Generous whitespace: sections should breathe (≥48px margins)",
        "Subtle hover effects: slight translate-y(-2px) + shadow increase"
    ]
)

NEOMORPHISM = DesignStyle(
    name="neomorphism",
    display_name="Neomorphism / 新拟态",
    description="Soft, extruded UI elements that appear to push out of or press into the background. Tactile, modern, and distinctive.",
    emoji="🫧",
    color_palette=ColorPalette(
        name="Neomorphism Soft Gray",
        primary="#2d3436",
        secondary="#636e72",
        accent="#6c5ce7",
        background="#e0e5ec",
        surface="#e0e5ec",
        text_primary="#2d3436",
        text_secondary="#636e72",
        success="#00b894",
        warning="#fdcb6e",
        error="#e17055",
        border="transparent"
    ),
    typography=TypographyRules(
        heading_font="'Poppins', 'Nunito', system-ui, sans-serif",
        body_font="'Poppins', 'Nunito', system-ui, sans-serif",
        mono_font="'JetBrains Mono', monospace",
        heading_weight="600",
        body_weight="400",
        line_height_heading=1.25,
        line_height_body=1.6,
        letter_spacing_heading="-0.01em",
        letter_spacing_body="0",
        scale_ratio=1.25
    ),
    spacing=SpacingSystem(
        base_unit=8,
        scale=[4, 8, 12, 16, 24, 32, 48, 64],
        padding_standard="20px 28px",
        margin_standard="24px 0",
        gap_standard="16px"
    ),
    animation=AnimationRules(
        transition_duration="250ms",
        easing_function="cubic-bezier(0.4, 0, 0.2, 1)",
        hover_scale="1.02",
        fade_duration="300ms",
        prefers_reduced_motion=True
    ),
    layout_patterns=[
        "Soft extruded cards with dual shadows (light + dark)",
        "Concave/convex toggle switches and buttons",
        "Consistent background color for both surface and page",
        "Rounded elements (border-radius: 12-20px)",
        "Subtle inner shadows for pressed states"
    ],
    anti_patterns=[
        "Hard borders or outlines",
        "Flat solid backgrounds on cards",
        "High contrast color schemes",
        "Sharp corners",
        "Heavy drop shadows"
    ],
    css_custom_properties={
        "--color-bg": "#e0e5ec",
        "--color-text": "#2d3436",
        "--color-text-muted": "#636e72",
        "--color-accent": "#6c5ce7",
        "--shadow-out": "6px 6px 12px #b8bec7, -6px -6px 12px #ffffff",
        "--shadow-in": "inset 4px 4px 8px #b8bec7, inset -4px -4px 8px #ffffff",
        "--radius": "16px",
        "--font-main": "'Poppins', system-ui, sans-serif"
    },
    tips=[
        "Background and card surface must be the SAME color",
        "Use dual shadows: one dark (bottom-right) + one light (top-left)",
        "Pressed state = inset shadows (swap direction)",
        "Keep border-radius generous (12-20px)",
        "Avoid hard borders — shadows define all structure"
    ]
)

GLASSMORPHISM = DesignStyle(
    name="glassmorphism",
    display_name="Glassmorphism / 毛玻璃",
    description="Frosted glass effect with backdrop blur, transparency, and vibrant backgrounds. Modern, airy, and visually striking.",
    emoji="🔮",
    color_palette=ColorPalette(
        name="Glassmorphism Vibrant",
        primary="#1e1b4b",
        secondary="#312e81",
        accent="#818cf8",
        background="#0f172a",
        surface="rgba(255, 255, 255, 0.1)",
        text_primary="#f1f5f9",
        text_secondary="#94a3b8",
        success="#34d399",
        warning="#fbbf24",
        error="#f87171",
        border="rgba(255, 255, 255, 0.18)"
    ),
    typography=TypographyRules(
        heading_font="'Outfit', 'Sora', system-ui, sans-serif",
        body_font="'Inter', 'Outfit', system-ui, sans-serif",
        mono_font="'JetBrains Mono', monospace",
        heading_weight="700",
        body_weight="400",
        line_height_heading=1.2,
        line_height_body=1.6,
        letter_spacing_heading="-0.02em",
        letter_spacing_body="0",
        scale_ratio=1.25
    ),
    spacing=SpacingSystem(
        base_unit=8,
        scale=[4, 8, 12, 16, 24, 32, 48, 64],
        padding_standard="24px 32px",
        margin_standard="32px 0",
        gap_standard="20px"
    ),
    animation=AnimationRules(
        transition_duration="300ms",
        easing_function="cubic-bezier(0.4, 0, 0.2, 1)",
        hover_scale="1.02",
        fade_duration="400ms",
        prefers_reduced_motion=True
    ),
    layout_patterns=[
        "Gradient or image backgrounds with visible depth",
        "Frosted glass cards (backdrop-filter: blur + bg-opacity)",
        "Vibrant gradient accents",
        "Floating elements with subtle shadows",
        "Light borders on glass surfaces (1px white at 18% opacity)"
    ],
    anti_patterns=[
        "Opaque solid backgrounds on cards",
        "White/light page backgrounds",
        "Hard drop shadows without blur",
        "Small border-radius",
        "Muted or desaturated color palettes"
    ],
    css_custom_properties={
        "--color-bg": "#0f172a",
        "--color-surface": "rgba(255, 255, 255, 0.1)",
        "--color-text": "#f1f5f9",
        "--color-text-muted": "#94a3b8",
        "--color-accent": "#818cf8",
        "--glass-blur": "16px",
        "--glass-bg": "rgba(255, 255, 255, 0.1)",
        "--glass-border": "rgba(255, 255, 255, 0.18)",
        "--radius": "16px",
        "--font-main": "'Outfit', system-ui, sans-serif"
    },
    tips=[
        "Always use backdrop-filter: blur() on glass surfaces",
        "Background must have visual content (gradient/image) for glass effect",
        "Use rgba() for surface backgrounds — never solid colors",
        "Add a subtle 1px white border at ~18% opacity on glass edges",
        "Pair with vibrant gradients for maximum visual impact"
    ]
)

WARM_EARTH = DesignStyle(
    name="warm-earth",
    display_name="Warm Earth / 暖色大地",
    description="Organic, warm color palette inspired by nature. Terracotta, sage, sand, and clay tones create a welcoming, human feel.",
    emoji="🌿",
    color_palette=ColorPalette(
        name="Warm Earth Tones",
        primary="#3d2c2e",
        secondary="#5c4033",
        accent="#c2703e",
        background="#faf6f1",
        surface="#ffffff",
        text_primary="#2c1810",
        text_secondary="#7a6652",
        success="#5a7247",
        warning="#c4883a",
        error="#b44b3f",
        border="#e8ddd3"
    ),
    typography=TypographyRules(
        heading_font="'Lora', 'Merriweather', Georgia, serif",
        body_font="'Source Sans 3', 'Nunito Sans', system-ui, sans-serif",
        mono_font="'JetBrains Mono', monospace",
        heading_weight="700",
        body_weight="400",
        line_height_heading=1.2,
        line_height_body=1.65,
        letter_spacing_heading="0",
        letter_spacing_body="0.01em",
        scale_ratio=1.25
    ),
    spacing=SpacingSystem(
        base_unit=8,
        scale=[4, 8, 12, 16, 24, 32, 48, 64, 96],
        padding_standard="24px 32px",
        margin_standard="32px 0",
        gap_standard="20px"
    ),
    animation=AnimationRules(
        transition_duration="250ms",
        easing_function="cubic-bezier(0.4, 0, 0.2, 1)",
        hover_scale="1.01",
        fade_duration="350ms",
        prefers_reduced_motion=True
    ),
    layout_patterns=[
        "Warm, cream/off-white backgrounds (#faf6f1)",
        "Organic shapes and soft border-radius (8-16px)",
        "Natural imagery and textures",
        "Earth-toned accent colors (terracotta, sage, clay)",
        "Serif headings for warmth + sans-serif body for readability"
    ],
    anti_patterns=[
        "Cool blue or purple color schemes",
        "Pure white backgrounds",
        "Harsh geometric shapes",
        "Neon or saturated accent colors",
        "Heavy dark themes"
    ],
    css_custom_properties={
        "--color-bg": "#faf6f1",
        "--color-surface": "#ffffff",
        "--color-text": "#2c1810",
        "--color-text-muted": "#7a6652",
        "--color-accent": "#c2703e",
        "--color-border": "#e8ddd3",
        "--font-heading": "'Lora', Georgia, serif",
        "--font-body": "'Source Sans 3', system-ui, sans-serif",
        "--radius": "12px",
        "--shadow-sm": "0 1px 3px rgba(60,44,46,0.06)",
        "--shadow-md": "0 4px 12px rgba(60,44,46,0.08)"
    },
    tips=[
        "Use warm cream backgrounds (#faf6f1) instead of pure white",
        "Terracotta (#c2703e) as primary accent — warm and inviting",
        "Serif headings create an organic, human feel",
        "Soft shadows with warm-tinted rgba values",
        "Pair with nature-inspired imagery for maximum warmth"
    ]
)


# ============================================================
# Style Registry
# ============================================================

ALL_STYLES: Dict[str, DesignStyle] = {
    "minimalist": MINIMALIST,
    "brutalist": BRUTALIST,
    "premium": PREMIUM,
    "neomorphism": NEOMORPHISM,
    "glassmorphism": GLASSMORPHISM,
    "warm-earth": WARM_EARTH,
}


def get_style(name: str) -> Optional[DesignStyle]:
    """Get a design style by name."""
    return ALL_STYLES.get(name.lower())


def list_styles() -> List[DesignStyle]:
    """List all available design styles."""
    return list(ALL_STYLES.values())


def get_style_names() -> List[str]:
    """Get all available style names."""
    return list(ALL_STYLES.keys())
