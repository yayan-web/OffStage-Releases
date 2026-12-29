#!/usr/bin/env python3
"""Regression tests for brand-watch triage and automatic issue thresholds."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import brand_watch


def repository(name, description="", *, owner="someone", fork=False):
    return {
        "full_name": owner + "/" + name,
        "html_url": "https://github.com/" + owner + "/" + name,
        "name": name,
        "description": description,
        "topics": [],
        "fork": fork,
    }


def classify(item):
    findings = brand_watch.triage([item], [])
    return findings[0] if findings else None


class BrandWatchTriageTests(unittest.TestCase):
    def test_same_name_projects_are_report_only(self):
        for name in ("offstage", "Offstage", "OFFSTAGE", "offstage-tools", "offstage_portfolio"):
            with self.subTest(name=name):
                finding = classify(repository(name))
                self.assertEqual(finding["confidence"], "low")
                self.assertEqual(finding["action"], "report-only")

    def test_brand_mention_and_marketing_only_does_not_open_issue(self):
        finding = classify(repository("offstage-guide", "OffStage 免费下载与使用说明"))
        self.assertEqual(finding["confidence"], "low")
        self.assertEqual(finding["action"], "report-only")

    def test_official_identifier_alone_is_report_only(self):
        finding = classify(repository("offstage-info", "Documentation: https://offstage.xin/"))
        self.assertEqual(finding["confidence"], "medium")
        self.assertEqual(finding["action"], "report-only")

    def test_risk_words_without_official_identifier_are_report_only(self):
        finding = classify(repository("offstage-cracked", "Free download, crack and activator included"))
        self.assertEqual(finding["confidence"], "low")
        self.assertEqual(finding["action"], "report-only")

    def test_identifier_with_generic_free_download_is_not_auto_issue(self):
        finding = classify(repository("offstage-download", "免费下载 OffStage：https://offstage.xin/"))
        self.assertEqual(finding["confidence"], "medium")
        self.assertEqual(finding["action"], "report-only")

    def test_official_identifier_with_tampering_signal_is_auto_issue(self):
        finding = classify(
            repository("offstage-repack", "OffStage crack repack — official installer from https://offstage.xin/")
        )
        self.assertEqual(finding["confidence"], "high")
        self.assertEqual(finding["action"], "auto-issue-for-human-review")
        self.assertIn("crack", finding["risk_terms"])
        self.assertIn("offstage.xin", finding["official_markers"])

    def test_store_id_and_strong_risk_signal_do_not_need_brand_in_name(self):
        finding = classify(
            repository("desktop-privacy-tools", "Activator bundle for Store product 9NPHG4SCR9MD")
        )
        self.assertEqual(finding["confidence"], "high")
        self.assertEqual(finding["action"], "auto-issue-for-human-review")
        self.assertIn("9nphg4scr9md", finding["official_markers"])

    def test_official_repositories_are_ignored(self):
        own = repository("OffStage-Releases", "Crack repack offstage.xin", owner="yayan-web")
        self.assertIsNone(classify(own))


if __name__ == "__main__":
    unittest.main()
