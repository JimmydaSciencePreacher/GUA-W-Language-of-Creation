import json
import unittest
from pathlib import Path

from clock.provenance import validate_graph, assessment_to_dict


class ProvenanceGraphTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path(__file__).parents[1] / 'clock' / 'data' / 'pap_berlin_13582.provenance.json'
        cls.fixture = json.loads(path.read_text(encoding='utf-8'))

    def test_papyrus_graph_has_unique_nodes_and_resolved_edges(self):
        result = validate_graph(self.fixture)
        self.assertTrue(result.valid, assessment_to_dict(result))
        self.assertEqual(result.node_count, 11)
        self.assertEqual(result.edge_count, 11)

    def test_unknown_edge_target_is_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph['edges'][0]['to'] = 'missing-node'
        result = validate_graph(graph)
        self.assertFalse(result.valid)
        self.assertTrue(any(issue.code == 'DANGLING_EDGE' for issue in result.issues))

    def test_duplicate_node_identifier_is_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph['nodes'].append(dict(graph['nodes'][0]))
        result = validate_graph(graph)
        self.assertFalse(result.valid)
        self.assertTrue(any(issue.code == 'DUPLICATE_NODE' for issue in result.issues))

    def test_unknown_relation_is_rejected(self):
        graph = json.loads(json.dumps(self.fixture))
        graph['edges'][0]['relation'] = 'guesses'
        result = validate_graph(graph)
        self.assertFalse(result.valid)
        self.assertTrue(any(issue.code == 'EDGE_RELATION' for issue in result.issues))

    def test_graph_without_witness_is_flagged(self):
        graph = {'graph_id': 'no-root', 'nodes': [{'id': 'n1', 'type': 'result', 'label': 'Result', 'status': 'draft', 'record': {}}], 'edges': []}
        result = validate_graph(graph)
        self.assertTrue(result.valid)
        self.assertTrue(any(issue.code == 'NO_WITNESS_ROOT' for issue in result.issues))


if __name__ == '__main__':
    unittest.main()
