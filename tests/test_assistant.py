import sys, pathlib, unittest
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
import assistant

class AssistantTest(unittest.TestCase):
    def test_stats(self):
        stats = assistant.report_stats(assistant.load_report(root / "data" / "reports.csv"))
        self.assertEqual(stats["North"]["orders"], 255)
        self.assertEqual(stats["South"]["complaints"], 6)
    def test_mock_summary(self):
        rows = assistant.load_report(root / "data" / "reports.csv")
        self.assertIn("mock", assistant.summarise(rows, assistant.get_provider("mock")))

if __name__ == "__main__":
    unittest.main()
