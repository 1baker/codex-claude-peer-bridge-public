import unittest

from peer_response import BridgeError, parse_collaboration_footer, parse_json_object


class PeerResponseTests(unittest.TestCase):
    def test_reads_recorded_json_without_running_suggestions(self):
        self.assertEqual(parse_json_object('status\n{"verdict":"challenge"}\n'),
                         {"verdict": "challenge"})
        with self.assertRaises(BridgeError):
            parse_json_object('status\n[1,2]\n')

    def test_reads_footer_and_does_not_take_next_field_for_empty_instruction(self):
        self.assertEqual(parse_collaboration_footer(
            "DRIFT: LOW - preserves scope\nNEXT INSTRUCTION: Review the example\n"
            "COLLAB VERDICT: CONTINUE\n"), ("LOW", "Review the example", "CONTINUE"))
        self.assertEqual(parse_collaboration_footer(
            "DRIFT: LOW\nNEXT INSTRUCTION: \nCOLLAB VERDICT: DONE\n"),
            ("LOW", "", "DONE"))
