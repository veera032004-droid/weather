import os
import sys
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from frontend import page_nav


class PageNavTests(unittest.TestCase):
    def test_switch_page_sets_active_page_and_reruns(self):
        mock_streamlit = MagicMock()
        mock_streamlit.session_state = {}

        with patch("frontend.page_nav.st", mock_streamlit):
            page_nav.switch_page("Profile")

        self.assertEqual(mock_streamlit.session_state["active_page"], "Profile")
        mock_streamlit.rerun.assert_called_once()

    def test_switch_page_maps_page_paths_to_labels(self):
        mock_streamlit = MagicMock()
        mock_streamlit.session_state = {}

        with patch("frontend.page_nav.st", mock_streamlit):
            page_nav.switch_page("pages/3_History.py")

        self.assertEqual(mock_streamlit.session_state["active_page"], "Search History")
        mock_streamlit.rerun.assert_called_once()


if __name__ == "__main__":
    unittest.main()
