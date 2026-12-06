from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from typing import Any

NODE_TYPES = {
    'witness', 'date_expression', 'transcription', 'translation',
    'normalization', 'historical_identification', 'calendar_rule',
    'regnal_rule', 'calculation_operation', 'result', 'review',
}
RELATIONS = {
    'contains_date_expression', 'transcribes', 'translates', 'normalizes',
    'proposes_identification', 'candidate_calendar_rule',
    'candidate_regnal_rule', 'used_by', 'produces', 'reviewed_by',
    'supports', 'contradicts', 'supersedes', 'derived_from',
}

@dataclass(frozen=True)
class GraphIssue:
    severity: str
    code: str
    location: str
    message: str

@dataclass(frozen=True)
class GraphAssessment:
    graph_id: str
    node_count: int
    edge_count: int
    issues: tuple[GraphIssue, ...]

    @property
    def valid(self) -> bool:
        return not any(issue.severity == 'ERROR' for issue in self.issues)

def validate_graph(graph: dict[str, Any]) -> GraphAssessment:
    issues: list[GraphIssue] = []
    graph_id = graph.get('graph_id') if isinstance(graph, dict) else None
    if not isinstance(graph, dict):
        return GraphAssessment('UNIDENTIFIED', 0, 0, (GraphIssue('ERROR', 'GRAPH_TYPE', '$', 'Graph must be an object.'),))
    if not isinstance(graph_id, str) or not graph_id.strip():
        issues.append(GraphIssue('ERROR', 'GRAPH_ID', 'graph_id', 'A non-empty graph_id is required.'))
        graph_id = 'UNIDENTIFIED'
    nodes = graph.get('nodes')
    edges = graph.get('edges')
    if not isinstance(nodes, list):
        issues.append(GraphIssue('ERROR', 'NODES_TYPE', 'nodes', 'nodes must be an array.'))
        nodes = []
    if not isinstance(edges, list):
        issues.append(GraphIssue('ERROR', 'EDGES_TYPE', 'edges', 'edges must be an array.'))
        edges = []
    node_ids: list[str] = []
    node_types: dict[str, str] = {}
    for index, node in enumerate(nodes):
        loc = f'nodes[{index}]'
        if not isinstance(node, dict):
            issues.append(GraphIssue('ERROR', 'NODE_TYPE', loc, 'Each node must be an object.'))
            continue
        node_id = node.get('id')
        node_type = node.get('type')
        if not isinstance(node_id, str) or not node_id.strip():
            issues.append(GraphIssue('ERROR', 'NODE_ID', loc, 'Each node requires a non-empty id.'))
            continue
        node_ids.append(node_id)
        if node_type not in NODE_TYPES:
            issues.append(GraphIssue('ERROR', 'NODE_KIND', loc + '.type', f'Unsupported node type: {node_type!r}.'))
        node_types[node_id] = node_type
        for field in ('label', 'status'):
            if not isinstance(node.get(field), str) or not node[field].strip():
                issues.append(GraphIssue('ERROR', 'NODE_FIELD', loc + '.' + field, f'{field} must be a non-empty string.'))
        if not isinstance(node.get('record'), dict):
            issues.append(GraphIssue('ERROR', 'NODE_RECORD', loc + '.record', 'record must be an object.'))
    for duplicate, count in Counter(node_ids).items():
        if count > 1:
            issues.append(GraphIssue('ERROR', 'DUPLICATE_NODE', duplicate, 'Node identifiers must be unique.'))
    edge_ids: list[str] = []
    for index, edge in enumerate(edges):
        loc = f'edges[{index}]'
        if not isinstance(edge, dict):
            issues.append(GraphIssue('ERROR', 'EDGE_TYPE', loc, 'Each edge must be an object.'))
            continue
        edge_id, source, target, relation = (edge.get('id'), edge.get('from'), edge.get('to'), edge.get('relation'))
        if not isinstance(edge_id, str) or not edge_id.strip():
            issues.append(GraphIssue('ERROR', 'EDGE_ID', loc, 'Each edge requires a non-empty id.'))
        else:
            edge_ids.append(edge_id)
        if relation not in RELATIONS:
            issues.append(GraphIssue('ERROR', 'EDGE_RELATION', loc + '.relation', f'Unsupported relation: {relation!r}.'))
        for field, endpoint in (('from', source), ('to', target)):
            if not isinstance(endpoint, str) or endpoint not in node_types:
                issues.append(GraphIssue('ERROR', 'DANGLING_EDGE', loc + '.' + field, f'Unknown node reference: {endpoint!r}.'))
        if source == target and source in node_types:
            issues.append(GraphIssue('ERROR', 'SELF_EDGE', loc, 'An edge cannot point from a node to itself.'))
    for duplicate, count in Counter(edge_ids).items():
        if count > 1:
            issues.append(GraphIssue('ERROR', 'DUPLICATE_EDGE', duplicate, 'Edge identifiers must be unique.'))
    if not any(node_type == 'witness' for node_type in node_types.values()):
        issues.append(GraphIssue('WARNING', 'NO_WITNESS_ROOT', 'nodes', 'No witness node is present; provenance cannot yet be anchored to a source witness.'))
    if not nodes:
        issues.append(GraphIssue('ERROR', 'EMPTY_GRAPH', 'nodes', 'A provenance graph must contain at least one node.'))
    return GraphAssessment(graph_id, len(nodes), len(edges), tuple(issues))

def assessment_to_dict(assessment: GraphAssessment) -> dict[str, Any]:
    return {
        'graph_id': assessment.graph_id,
        'valid': assessment.valid,
        'node_count': assessment.node_count,
        'edge_count': assessment.edge_count,
        'issues': [
            {'severity': item.severity, 'code': item.code, 'location': item.location, 'message': item.message}
            for item in assessment.issues
        ],
    }
