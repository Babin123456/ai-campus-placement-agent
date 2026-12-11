"""
Tests for reduced-motion accessibility support (Issue #1602).
"""
import os


def test_reduced_motion_css_disables_animations():
    css_path = os.path.join(os.path.dirname(__file__), "..", "static", "css", "reduced_motion.css")
    assert os.path.exists(css_path)
    content = open(css_path, encoding="utf-8").read()
    assert "@media (prefers-reduced-motion: reduce)" in content
    assert "scroll-behavior: auto" in content
    assert "animation: none" in content


def test_reduced_motion_js_helper_exists():
    js_path = os.path.join(
        os.path.dirname(__file__), "..", "static", "js", "modules", "reduced_motion.js"
    )
    assert os.path.exists(js_path)
    content = open(js_path, encoding="utf-8").read()
    assert "prefersReducedMotion" in content
    assert "getSafeScrollBehavior" in content
    assert "getSafeAnimationDurationMs" in content
