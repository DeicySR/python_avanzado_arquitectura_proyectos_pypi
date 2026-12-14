"""Tests for cli."""

import unittest
from unittest.mock import MagicMock, patch

from platzi_news.io.cli import main


class TestCLI(unittest.IsolatedAsyncioTestCase):
    """Test CLI functions."""

    @patch("platzi_news.io.cli.NewsService", autospec=True)
    async def test_main_search_command(self, mock_service_class: MagicMock) -> None:
        """Test main function with search command."""
        mock_service = mock_service_class.return_value
        mock_service.asearch_articles.return_value = []

        with (
            patch(
                "sys.argv",
                ["platzi-news", "search", "test", "--source", "guardian"],
            ),
            self.assertRaises(SystemExit) as context,
        ):
            await main()

        mock_service.asearch_articles.assert_awaited_once_with("guardian", "test")
        self.assertEqual(context.exception.code, 0)

    @patch("platzi_news.io.cli.NewsService", autospec=True)
    async def test_main_ask_command(self, mock_service_class: MagicMock) -> None:
        """Test main function with ask command."""
        mock_service = mock_service_class.return_value
        mock_service.asearch_articles.return_value = []
        mock_service.analyze_articles.return_value = "Answer"

        with (
            patch(
                "sys.argv",
                ["platzi-news", "ask", "test", "question", "--source", "guardian"],
            ),
            self.assertRaises(SystemExit) as context,
        ):
            await main()

        mock_service.asearch_articles.assert_awaited_once_with("guardian", "test")
        mock_service.analyze_articles.assert_called_once_with([], "question")
        self.assertEqual(context.exception.code, 0)

    async def test_main_no_command(self) -> None:
        """Test main with no command."""
        with (
            patch("sys.argv", ["platzi-news"]),
            self.assertRaises(SystemExit) as context,
        ):
            await main()

        self.assertEqual(context.exception.code, 1)

    @patch("platzi_news.io.cli.NewsService", autospec=True)
    async def test_main_exception_handling(self, mock_service_class: MagicMock) -> None:
        """Test main handles exceptions."""
        mock_service_class.side_effect = Exception("Test error")

        with (
            patch(
                "sys.argv",
                ["platzi-news", "search", "test", "--source", "guardian"],
            ),
            self.assertRaises(SystemExit) as context,
        ):
            await main()

        self.assertEqual(context.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
