#!/usr/bin/env python3
"""Tests for the viewer and the app's own files. Standard library and node;
no machine, no Quartz install, no network. The creative script is tested
in the skills library (social-post/test).

    python3 scripts/test_viewer.py
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPTS = os.path.dirname(os.path.abspath(__file__))
APP = os.path.dirname(SCRIPTS)
sys.path.insert(0, SCRIPTS)


def put(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb" if isinstance(content, bytes) else "w") as fh:
        fh.write(content)


import viewer  # noqa: E402


class Viewer(unittest.TestCase):
    """The viewer's own logic, against a scratch app and a fake Quartz; no
    Quartz install and no network."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.app = os.path.join(self.tmp, "app")
        shutil.copytree(os.path.join(APP, "viewer"), os.path.join(self.app, "viewer"))
        self.quartz = os.path.join(self.tmp, "quartz", "quartz-v5.0.0")
        os.makedirs(os.path.join(self.quartz, "quartz", "plugins", "pageTypes"))
        self.saved = (viewer.ROOT, viewer.VIEWER, viewer.QUARTZ_DIR)
        viewer.ROOT, viewer.VIEWER, viewer.QUARTZ_DIR = self.app, os.path.join(self.app, "viewer"), self.quartz

    def tearDown(self):
        viewer.ROOT, viewer.VIEWER, viewer.QUARTZ_DIR = self.saved
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_home_page_lists_every_section_from_the_start_and_takes_the_business_name(self):
        fresh = viewer.home_page()
        self.assertIn("title: \"Marketing\"", fresh)
        for target, label, _ in viewer.HOME_ROWS:
            self.assertIn(f"- [{label}]({target})", fresh)
        self.assertIn("Deliverables tab", fresh)
        put(os.path.join(self.app, "public", "business.md"), "---\nname: \"Joe's #1 Heating\"\n---\n")
        self.assertIn('title: "Joe\'s #1 Heating marketing"', viewer.home_page())

    def test_stage_links_the_folders_and_files_and_never_copies(self):
        put(os.path.join(self.app, "plan.md"), "# Plan\n")
        content = os.path.join(self.tmp, "content")
        viewer.stage(content)
        for name in viewer.FOLDERS:
            self.assertTrue(os.path.islink(os.path.join(content, name)), name)
            self.assertTrue(os.path.isdir(os.path.join(self.app, name)), name)
        self.assertTrue(os.path.islink(os.path.join(content, "plan.md")))
        self.assertFalse(os.path.exists(os.path.join(content, "results.md")))
        self.assertTrue(os.path.isfile(os.path.join(content, "index.md")))
        viewer.stage(content)  # again: the old links are replaced, not doubled
        self.assertTrue(os.path.islink(os.path.join(content, "plan.md")))

    def test_config_fills_the_local_plugins_and_the_title(self):
        text = viewer.config_text()
        self.assertIn('"**/*.[hH][tT][mM][lL]"', text)
        self.assertNotIn("@LEFT_OUT@", text)
        self.assertNotIn("@SAFE_TEXT@", text)
        self.assertNotIn("@CREATIVE_FILES@", text)
        self.assertNotIn("@SWATCHES@", text)
        self.assertIn(os.path.join(self.app, "viewer", "creative-files"), text)
        self.assertIn("pageTitle: Marketing", text)
        put(os.path.join(self.app, "public", "business.md"), "---\nname: Acme\n---\n")
        self.assertIn('pageTitle: "Acme marketing"', viewer.config_text())
        self.assertIn("baseUrl: localhost", viewer.config_text())
        self.assertIn("baseUrl: acme-marketing.taskandtool.app",
                      viewer.config_text("acme-marketing.taskandtool.app"))
        lock = json.loads(viewer.lock_text())

        self.assertEqual(lock["plugins"]["creative-files"]["commit"], "local")
        self.assertEqual(lock["plugins"]["safe-text"]["commit"], "local")
        self.assertEqual(lock["plugins"]["swatches"]["commit"], "local")

    def test_the_quartz_patches_apply_once_and_refuse_other_code(self):
        dispatcher = os.path.join(self.quartz, "quartz/plugins/pageTypes/dispatcher.ts")
        ignore = os.path.join(self.quartz, ".gitignore")
        shipped, listing = viewer.QUARTZ_PATCHES[0][1], viewer.QUARTZ_PATCHES[1][1]
        put(dispatcher, "before\n" + shipped + "between\n" + listing + "after\n")
        put(ignore, ".DS_Store\nnode_modules\npublic\nprof\ntsconfig.tsbuildinfo\n.quartz-cache\nprivate/\n.replit\n")
        viewer.patch_quartz()
        viewer.patch_quartz()
        with open(dispatcher) as f:
            self.assertEqual(f.read(), "before\n" + viewer.QUARTZ_PATCHES[0][2] + "between\n"
                             + viewer.QUARTZ_PATCHES[1][2] + "after\n")
        with open(ignore) as f:
            lines = f.read().split("\n")
        for gone in ("public", "prof", "private/"):
            self.assertNotIn(gone, lines)
        self.assertIn("node_modules", lines)
        # A Quartz whose dispatcher changed but kept the line we keep: refused.
        put(dispatcher, "      ve.tree.children = htmlAst.children\n      other\n      ve.vfile.data.htmlAst = htmlAst\n")
        with self.assertRaises(viewer.Failed):
            viewer.patch_quartz()

    def test_left_out_matches_any_letter_case(self):
        import fnmatch
        def left_out(path):
            return any(fnmatch.fnmatchcase(path, pat.replace("**/", "*")) for pat in viewer.LEFT_OUT)
        for path in ("raw/site/a/page.HTML", "raw/site/a/b.Htm", "raw/x/logo.SVG", "media/a.shtml",
                     "raw/a.xht", "raw/a.XSL", "raw/a.js", "raw/_cache/x.md", "raw/a.MHT", "raw/x/a.svgz"):
            self.assertTrue(left_out(path), path)
        for path in ("creatives/2026-10-01-a/v1.png", "brand/logo.svg", "raw/site/a/pages/home.md"):
            self.assertFalse(left_out(path), path)

    def test_a_plugin_link_to_another_folder_is_cleared(self):
        plugins = os.path.join(self.quartz, ".quartz", "plugins")
        os.makedirs(plugins)
        os.symlink(os.path.join(self.app, "viewer", "safe-text"), os.path.join(plugins, "safe-text"))
        self.assertFalse(viewer.clear_stale_plugin_links())
        os.symlink(os.path.join(self.tmp, "gone", "creative-files"), os.path.join(plugins, "creative-files"))
        self.assertTrue(viewer.clear_stale_plugin_links())
        self.assertFalse(os.path.lexists(os.path.join(plugins, "creative-files")))
        self.assertTrue(os.path.islink(os.path.join(plugins, "safe-text")))

    def test_serve_restarts_after_a_crash(self):
        marker = os.path.join(self.tmp, "runs")
        # Crashes on its first run, then exits clean: the loop starts it twice.
        script = (f"import os,sys; p={marker!r}; n=os.path.exists(p); open(p,'a').write('x'); "
                  "sys.exit(0 if n else 1)")
        os.makedirs(self.quartz, exist_ok=True)
        self.assertEqual(viewer.serve(lambda: [sys.executable, "-c", script], pause=lambda _s: None), 0)
        with open(marker) as f:
            self.assertEqual(f.read(), "xx")

    def test_serve_gives_up_on_a_crash_loop(self):
        os.makedirs(self.quartz, exist_ok=True)
        with self.assertRaises(viewer.Failed) as e:
            viewer.serve(lambda: [sys.executable, "-c", "raise SystemExit(1)"],
                         clock=lambda: 100.0, pause=lambda _s: None)
        self.assertIn("5 times in a minute", str(e.exception))

    def test_a_missing_or_misplaced_plugin_is_caught(self):
        plugins = os.path.join(self.quartz, ".quartz", "plugins")
        with open(os.path.join(self.app, "viewer", "quartz.lock.json")) as f:
            names = list(json.load(f)["plugins"])
        for name in names:
            put(os.path.join(plugins, name, "package.json"), "{}")
        self.assertEqual(viewer.plugins_missing(), list(viewer.LOCAL_PLUGINS))   # not linked yet
        for name in viewer.LOCAL_PLUGINS:
            os.symlink(os.path.join(self.app, "viewer", name), os.path.join(plugins, name))
        self.assertEqual(viewer.plugins_missing(), [])
        os.unlink(os.path.join(plugins, names[0], "package.json"))
        self.assertEqual(viewer.plugins_missing(), [names[0]])

    def test_a_build_without_its_plugins_fails_and_ships_nothing(self):
        def quartz_build(args, cwd, what):
            put(os.path.join(self.app, "dist", "index.html"), "<p>built</p>")
            return "Parsing input files\nFailed to load plugin safe-text: Cannot find module\n"
        with mock.patch.object(viewer, "install", lambda: False), \
                mock.patch.object(viewer, "stage", lambda content, base_url=None: None), \
                mock.patch.object(viewer, "production_host", lambda: None), \
                mock.patch.object(viewer, "run", quartz_build):
            with self.assertRaises(viewer.Failed) as e:
                viewer.build()
        self.assertIn("without all its plugins", str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(self.app, "dist")))

    def test_creative_files_plugin(self):
        script = r"""
        import * as m from "./index.js"
        const out = {}
        out.title = m.titleFromFolder("us-vs-them-roof-leak")
        out.refused = ["../x.png", "a/b.png", "javascript:x", "", 3].map(m.fileNode)
        out.image = m.fileNode("v1.png").children[0].url
        out.video = m.fileNode("shot-1.mp4").data
        out.cta = m.label("cta")
        const nodes = m.pieceNodes({ copy: { headline: "Hi", cta: "Book" }, files: ["v1.png"] })
        out.headings = nodes.filter((n) => n.type === "heading").map((n) => n.children[0].value)
        // a post is one card, as the feed shows it: caption, then its picture; no separate Files
        const post = m.pieceNodes({ kind: "post", platform: "facebook", files: ["v1.png"],
                                    copy: { caption: "Line one\n\nWho fitted yours?", hashtags: "#local" } })
        out.postHeadings = post.filter((n) => n.type === "heading").map((n) => n.children[0].value)
        const card = post[1]
        out.card = [card.data.hName, card.children[0].children[0].value, card.children[1].children[0].url]
        out.ad = m.cardNodes({ kind: "ad", platform: "meta", files: [], copy: { primary_text: "P", headline: "H", cta: "Book" } })[0].children[0].value
        out.email = m.cardNodes({ kind: "newsletter", files: ["a.png"] })
        // the transform: a creative becomes its folder's page, titled by the folder
        const plugin = m.default().markdownPlugins({ allSlugs: [] })[0]()
        const tree = { type: "root", children: [] }
        const file = { data: { relativePath: "creatives/2026-10-01-us-vs-them/creative.md",
                               slug: "creatives/2026-10-01-us-vs-them/creative",
                               frontmatter: { title: "creative", files: ["v1.png"] } } }
        plugin(tree, file)
        out.inserted = tree.children.map((n) => n.type === "heading" ? n.children[0].value : n.data?.hName ?? n.type)
        out.slug = file.data.slug
        out.pageTitle = file.data.frontmatter.title
        const media = { data: { relativePath: "media/_index.md", frontmatter: { title: "_index" } } }
        plugin({ type: "root", children: [] }, media)
        out.mediaTitle = media.data.frontmatter.title
        console.log(JSON.stringify(out))
        """
        r = subprocess.run(["node", "--input-type=module", "-e", script], capture_output=True, text=True,
                           cwd=os.path.join(APP, "viewer", "creative-files"))
        self.assertEqual(r.returncode, 0, r.stderr)
        out = json.loads(r.stdout)
        self.assertEqual(out["title"], "Us vs them roof leak")
        self.assertEqual(out["refused"], [None] * 5)
        self.assertEqual(out["image"], "v1.png")
        self.assertEqual(out["video"]["hName"], "video")
        self.assertEqual(out["cta"], "Call to action")
        self.assertEqual(out["headings"], ["Copy", "File"])
        self.assertEqual(out["postHeadings"], ["Facebook post", "Copy"])
        self.assertEqual(out["card"], ["div", "Line one\n\nWho fitted yours?\n\n#local", "v1.png"])
        self.assertEqual(out["ad"], "Facebook ad")
        self.assertEqual(out["email"], [])
        self.assertEqual(out["inserted"], ["File", "paragraph"])
        self.assertEqual(out["slug"], "creatives/2026-10-01-us-vs-them/index")
        self.assertEqual(out["pageTitle"], "Us vs them")
        self.assertEqual(out["mediaTitle"], "Media")

    def test_swatches_plugin(self):
        script = r"""
        import { swatch } from "./index.js"
        const code = (value) => ({ type: "inlineCode", value })
        const tree = { type: "root", children: [code("#4e3223"), code("#4e322"), code("#fff; x:url(y)"), code("npm run dev")] }
        swatch(tree)
        console.log(JSON.stringify(tree.children.map((n) => n.data?.hProperties?.style ?? null)))
        """
        r = subprocess.run(["node", "--input-type=module", "-e", script], capture_output=True, text=True,
                           cwd=os.path.join(APP, "viewer", "swatches"))
        self.assertEqual(r.returncode, 0, r.stderr)
        styles = json.loads(r.stdout)
        self.assertTrue(styles[0].startswith("border-left: 1.2em solid #4e3223;"))
        self.assertEqual(styles[1:], [None, None, None])


class Words(unittest.TestCase):
    def test_no_tells_of_ai_written_text(self):
        """Every line of the scripts, the skills and AGENTS.md, through the tropes skill's scan."""
        r = subprocess.run(["node", ".claude/skills/tropes/tropes.mjs", "--scan", "scripts", ".claude", "AGENTS.md"],
                           cwd=APP, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=1)
