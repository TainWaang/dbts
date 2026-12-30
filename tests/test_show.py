# SPDX-License-Identifier: MIT

import lxml.html

from tests.tools import (
    TestCase,
    assert_equal,
)

from lib.cmd import show as M

class test_extract_attachments(TestCase):

    def extract(self, following):
        html = lxml.html.fromstring(
            '<div><pre class="mime">[<a href="?msg=5;att=1">a.txt</a> (text/plain)]</pre>'
            + following + '</div>'
        )
        return M.extract_attachments(html)

    expected = {5: [('a.txt', '?msg=5;att=1', 'text/plain')]}

    def test_last_attachment(self):
        assert_equal(self.extract(''), self.expected)

    def test_inline_message(self):
        assert_equal(self.extract('<!-- comment --><pre class="message">body</pre>'), {})

    def test_intervening_element(self):
        assert_equal(self.extract('<hr><pre class="message">body</pre>'), self.expected)

    def test_pre_without_class(self):
        assert_equal(self.extract('<pre>other</pre>'), self.expected)

# vim:ts=4 sts=4 sw=4 et
