"""Gender data must stay in sync: sprites, characters.json, and the table in skill/karakter.md."""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_narasi as cn


TABLE = """# Karakter

## Karakter (pemeran)

| Karakter | Jenis kelamin | Sosok |
|---|---|---|
| **Ibnul** | pria | anak muda |
| **Gufron** | pria | tetua |

## Suara karakter
"""


def write_tree(root, genders, table=TABLE, sprites=('ibnul', 'gufron')):
    lib = Path(root) / 'asset_library'
    (lib / 'sprites').mkdir(parents=True)
    for name in sprites:
        (lib / 'sprites' / name).mkdir()
    (Path(root) / 'skill').mkdir()
    (Path(root) / 'skill' / 'karakter.md').write_text(table, encoding='utf-8')
    if genders is not None:
        (lib / 'characters.json').write_text(json.dumps(genders), encoding='utf-8')


class GenderCheck(unittest.TestCase):
    def test_ok_when_json_table_and_sprites_agree(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}})
            self.assertEqual(cn.check_genders(root), [])

    def test_fail_when_json_missing(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, None)
            fails = cn.check_genders(root)
            self.assertTrue(any('characters.json' in f for f in fails))

    def test_fail_when_sprite_missing_from_json(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}})
            fails = cn.check_genders(root)
            self.assertTrue(any('gufron' in f and 'characters.json' in f for f in fails))

    def test_fail_when_json_has_unknown_name(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}, 'sari': {'gender': 'wanita'}})
            fails = cn.check_genders(root)
            self.assertTrue(any('sari' in f for f in fails))

    def test_fail_when_gender_is_not_pria_or_wanita(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'lain'}})
            fails = cn.check_genders(root)
            self.assertTrue(any('gufron' in f and 'pria' in f for f in fails))

    def test_fail_when_table_disagrees_with_json(self):
        table = TABLE.replace('| **Gufron** | pria |', '| **Gufron** | wanita |')
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}}, table=table)
            fails = cn.check_genders(root)
            self.assertTrue(any('Gufron' in f or 'gufron' in f for f in fails))

    def test_fail_when_table_row_missing(self):
        table = TABLE.replace('| **Gufron** | pria | tetua |\n', '')
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}}, table=table)
            fails = cn.check_genders(root)
            self.assertTrue(any('gufron' in f.lower() for f in fails))

    def test_fail_when_json_is_invalid(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}})
            Path(root, 'asset_library', 'characters.json').write_text('{', encoding='utf-8')
            fails = cn.check_genders(root)
            self.assertTrue(any('not valid JSON' in f for f in fails))

    def test_fail_when_json_is_not_an_object(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, ['ibnul'])
            fails = cn.check_genders(root)
            self.assertTrue(any('object of character names' in f for f in fails))

    def test_fail_when_gender_key_missing(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {}, 'gufron': {'gender': 'pria'}})
            fails = cn.check_genders(root)
            self.assertTrue(any('ibnul' in f and 'pria' in f for f in fails))

    def test_fail_when_table_gender_is_invalid(self):
        table = TABLE.replace('| **Gufron** | pria |', '| **Gufron** | lain |')
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'lain'}}, table=table)
            fails = cn.check_genders(root)
            self.assertTrue(any('gufron' in f and 'skill/karakter.md' in f for f in fails))

    def test_fail_when_jenis_kelamin_column_missing(self):
        table = """# Karakter

## Karakter (pemeran)

| Karakter | Sosok |
|---|---|
| **Ibnul** | anak muda |
| **Gufron** | tetua |
"""
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}}, table=table)
            fails = cn.check_genders(root)
            self.assertTrue(any('Jenis kelamin' in f for f in fails))

    def test_fail_when_karakter_md_missing(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}})
            Path(root, 'skill', 'karakter.md').unlink()
            fails = cn.check_genders(root)
            self.assertTrue(any('karakter.md is missing' in f for f in fails))

    def test_sprite_names_empty_without_folder(self):
        with tempfile.TemporaryDirectory() as root:
            self.assertEqual(cn.sprite_names(root), set())

    def test_sprite_names_ignores_files(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}})
            Path(root, 'asset_library', 'sprites', 'cut_sheet.py').write_text('', encoding='utf-8')
            self.assertEqual(cn.sprite_names(root), {'ibnul', 'gufron'})

    def test_fail_when_json_row_is_not_an_object(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': 'pria', 'gufron': {'gender': 'pria'}})
            fails = cn.check_genders(root)
            self.assertTrue(any('ibnul' in f and 'pria' in f for f in fails))

    def test_table_genders_skips_unmarked_and_short_rows(self):
        unmarked = """## Karakter (pemeran)
| Karakter | Jenis kelamin |
|---|---|
| Gufron | pria |
"""
        short = """## Karakter (pemeran)
| Karakter | Jenis kelamin | Sosok |
|---|---|---|
| **Ibnul** |
"""
        self.assertEqual(cn.table_genders(unmarked), {})
        self.assertEqual(cn.table_genders(short), {})

    def test_table_skips_short_and_unmarked_rows(self):
        table = """# Karakter

## Karakter (pemeran)

| Karakter | Jenis kelamin | Sosok |
|---|---|---|
| **Ibnul** | pria | anak muda |
| |
| Gufron | pria | tetua |
| **Gufron** | pria | tetua |
"""
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, {'ibnul': {'gender': 'pria'}, 'gufron': {'gender': 'pria'}}, table=table)
            self.assertEqual(cn.check_genders(root), [])

    def test_repo_characters_pass(self):
        root = Path(__file__).resolve().parents[1]
        self.assertEqual(cn.check_genders(root), [])

    def test_main_exits_1_when_characters_disagree(self):
        with tempfile.TemporaryDirectory() as root:
            write_tree(root, None)
            buf = io.StringIO()
            with patch.object(cn, 'ROOT', root), patch.object(sys, 'argv', ['check_narasi.py']), redirect_stdout(buf):
                with self.assertRaises(SystemExit) as raised:
                    cn.main()
            self.assertEqual(raised.exception.code, 1)
            self.assertIn('characters: FAIL', buf.getvalue())

    def test_main_passes_when_characters_agree(self):
        buf = io.StringIO()
        with patch.object(sys, 'argv', ['check_narasi.py']), redirect_stdout(buf):
            with self.assertRaises(SystemExit) as raised:
                cn.main()
        self.assertEqual(raised.exception.code, 0)
        self.assertNotIn('characters: FAIL', buf.getvalue())


if __name__ == '__main__':
    unittest.main()
