"""Redraw 'Usulkan Peribahasa' (engine/mockui.py), ARB text only.

The recorded Peribahasa still shows the list, not the contribute form, so the
form with the Makna field is redrawn for beat 8 (kanan).
Layout follows mobile phrase_contribute_page.dart: multiline entry field
(label 'Peribahasa'), gap 12, multiline Makna field, footer button.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'engine'))
from mockui import Mock, TYPE

m = Mock()
y = m.header('Usulkan Peribahasa')
y = m.field(y + 16, label='Peribahasa', hint='Tulis Peribahasa di sini', h=52)
y = m.field(y + 12, label='Makna', hint='Arti atau penjelasan singkat', h=52)
m.button(m.h - 58, 'Kirim Usulan')
m.save(os.path.join(os.path.dirname(__file__), '..', '..', 'input', 'mock_usulkan_peribahasa.png'))
print('saved')
