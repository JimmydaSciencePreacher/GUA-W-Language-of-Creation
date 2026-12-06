from __future__ import annotations

from collections import Counter, defaultdict, deque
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

# These relations describe lineage/dependency. A cycle in this subgraph
# would make the direction of derivation ambiguous.
ACYCLIC_RELATIONS = RELATIONS - {'supports', 'contradicts', 'reviewed_by'}

# The relation name is part of the evidence: endpoints must have compatible
# record types. Broad evidentiary relations remain deliberately permissive.
RELATION_TYPES = {
    'contains_date_expression': ({'witness'}, {'date_expression'}),
    'transcribes': ({'witness'}, {'transcription'}),
    'translates': ({'transcription', 'date_expression'}, {'translation'}),
    'normalizes': ({'date_expression', 'transcription', 'translation'}, {'normalization'}),
    'proposes_identification': ({'normalization', 'date_expression', 'transcription'}, {'historical_identification'}),
    'candidate_calendar_rule': ({'normalization', 'historical_identification'}, {'calendar_rule'}),
    'candidate_regnal_rule': ({'normalization', 'historical_identification'}, {'regnal_rule'}),
    'used_by': (NODE_TYPES - {'result', 'review'}, {'calculation_operation'}),
    'produces': ({'calculation_operation'}, {'result'}),
    'reviewed_by': ({'review'}, NODE_TYPES - {'review'}),
    'supports': (NODE_TYPES, NODE_TYPES),
    'contradicts': (NODE_TYPES, NODE_TYPES),
    'supersedes': (NODE_TYPES, NODE_TYPES),
    'derived_from': (NODE_TYPES, NODE_TYPES),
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


@dataclass(frozen=True)
class DependencyAssessment:
    result_id: str
    reachable_node_ids: tuple[str, ...]
    witness_ids: tuple[str, ...]
    operation_ids: tuple[str, ...]
    unresolved_node_ids: tuple[str, ...]
    missing_manifest_operation_ids: tuple[str, ...]

    @property
    def complete(self) -> bool:
        return (
            bool(self.witness_ids)
            and bool(self.operation_ids)
            and not self.unresolved_node_ids
            and not self.missing_manifest_operation_ids
        )


def _dependency_cycles(edges: list[dict[str, Any]], known_ids: set[str]) -> list[list[str]]:
    adjacency: dict[str, list[str]] = defaultdict(list)
    for edge in edges:
        if edge.get('relation') in ACYCLIC_RELATIONS:
            source, target = edge.get('from'), edge.get('to')
            if source in known_ids and target in known_ids:
                adjacency[source].append(target)

    state: dict[str, int] = {}
    stack: list[str] = []
    cycles: list[list[str]] = []

    def visit(node_id: str) -> None:
        state[node_id] = 1
        stack.append(node_id)
        for target in adjacency.get(node_id, []):
            if state.get(target, 0) == 0:
                visit(target)
            elif state.get(target) == 1:
                start = stack.index(target)
                cycle = stack[start:] + [target]
                if cycle not in cycles:
                    cycles.append(cycle)
        stack.pop()
        state[node_id] = 2

    for node_id in known_ids:
        if state.get(node_id, 0) == 0:
            visit(node_id)
    return cycles


def validate_graph(graph: dict[str, Any]) -> GraphAssessment:
    """Check graph structure, relation endpoint types, revision links, and lineage cycles."""
    issues: list[GraphIssue] = []
    if not isinstance(graph, dict):
        return GraphAssessment(
            'UNIDENTIFIED', 0, 0,
            (GraphIssue('ERROR', 'GRAPH_TYPE', '$', 'Graph must be an object.'),),
        )

    graph_id = graph.get('graph_id')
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
    node_records: dict[str, dict[str, Any]] = {}
    for index, node in enumerate(nodes):
        loc = f'nodes[{index}]'
        if not isinstance(node, dict):
            issues.append(GraphIssue('ERROR', 'NODE_TYPE', loc, 'Each node must be an object.'))
            continue
        node_id, node_type = node.get('id'), node.get('type')
        if not isinstance(node_id, str) or not node_id.strip():
            issues.append(GraphIssue('ERROR', 'NODE_ID', loc, 'Each node requires a non-empty id.'))
            continue
        node_ids.append(node_id)
        if node_type not in NODE_TYPES:
            issues.append(GraphIssue('ERROR', 'NODE_KIND', loc + '.type', f'Unsupported node type: {node_type!r}.'))
        node_types[node_id] = node_type
        node_records[node_id] = node
        for field in ('label', 'status'):
            if not isinstance(node.get(field), str) or not node[field].strip():
                issues.append(GraphIssue('ERROR', 'NODE_FIELD', loc + '.' + field, f'{field} must be a non-empty string.'))
        if not isinstance(node.get('record'), dict):
            issues.append(GraphIssue('ERROR', 'NODE_RECORD', loc + '.record', 'record must be an object.'))
        revision = node.get('revision')
        if revision is not None and (not isinstance(revision, int) or isinstance(revision, bool) or revision < 1):
            issues.append(GraphIssue('ERROR', 'REVISION_VALUE', loc + '.revision', 'revision must be a positive integer when supplied.'))

    for duplicate, count in Counter(node_ids).items():
        if count > 1:
            issues.append(GraphIssue('ERROR', 'DUPLICATE_NODE', duplicate, 'Node identifiers must be unique.'))

    edge_ids: list[str] = []
    for index, edge in enumerate(edges):
        loc = f'edges[{index}]'
        if not isinstance(edge, dict):
            issues.append(GraphIssue('ERROR', 'EDGE_TYPE', loc, 'Each edge must be an object.'))
            continue
        edge_id, source, target, relation = (
            edge.get('id'), edge.get('from'), edge.get('to'), edge.get('relation')
        )
        if not isinstance(edge_id, str) or not edge_id.strip():
            issues.append(GraphIssue('ERROR', 'EDGE_ID', loc, 'Each edge requires a non-empty id.'))
        else:
            edge_ids.append(edge_id)
        if relation not in RELATIONS:
            issues.append(GraphIssue('ERROR', 'EDGE_RELATION', loc + '.relation', f'Unsupported relation: {relation!r}.'))
        endpoints_exist = True
        for field, endpoint in (('from', source), ('to', target)):
            if not isinstance(endpoint, str) or endpoint not in node_types:
                issues.append(GraphIssue('ERROR', 'DANGLING_EDGE', loc + '.' + field, f'Unknown node reference: {endpoint!r}.'))
                endpoints_exist = False
        if source == target and source in node_types:
            issues.append(GraphIssue('ERROR', 'SELF_EDGE', loc, 'An edge cannot point from a node to itself.'))
        if endpoints_exist and relation in RELATION_TYPES:
            allowed_source, allowed_target = RELATION_TYPES[relation]
            source_type, target_type = node_types[source], node_types[target]
            if source_type not in allowed_source or target_type not in allowed_target:
                issues.append(GraphIssue(
                    'ERROR', 'RELATION_TYPE_MISMATCH', loc,
                    f'{relation} does not allow {source_type} -> {target_type}.',
                ))
        if endpoints_exist and relation == 'supersedes':
            old_revision = node_records[source].get('revision')
            new_revision = node_records[target].get('revision')
            if node_types[source] != node_types[target]:
                issues.append(GraphIssue('ERROR', 'SUPERSESSION_TYPE', loc, 'A record may supersede only a record of the same type.'))
            elif not all(isinstance(value, int) and not isinstance(value, bool) for value in (old_revision, new_revision)):
                issues.append(GraphIssue('ERROR', 'SUPERSESSION_REVISION', loc, 'Both superseding records require integer revisions.'))
            elif new_revision <= old_revision:
                issues.append(GraphIssue('ERROR', 'SUPERSESSION_ORDER', loc, 'The superseding record must have a higher revision number.'))

    for duplicate, count in Counter(edge_ids).items():
        if count > 1:
            issues.append(GraphIssue('ERROR', 'DUPLICATE_EDGE', duplicate, 'Edge identifiers must be unique.'))

    known_ids = set(node_types)
    for cycle in _dependency_cycles(edges, known_ids):
        issues.append(GraphIssue('ERROR', 'DEPENDENCY_CYCLE', 'edges', 'Dependency cycle: ' + ' -> '.join(cycle)))

    if not any(node_type == 'witness' for node_type in node_types.values()):
        issues.append(GraphIssue('WARNING', 'NO_WITNESS_ROOT', 'nodes', 'No witness node is present; provenance cannot yet be anchored to a source witness.'))
    if not nodes:
        issues.append(GraphIssue('ERROR', 'EMPTY_GRAPH', 'nodes', 'A provenance graph must contain at least one node.'))

    return GraphAssessment(graph_id, len(nodes), len(edges), tuple(issues))


def assess_dependency_closure(graph: dict[str, Any], result_id: str) -> DependencyAssessment:
    """Walk upstream dependencies from one result and report missing or unresolved lineage."""
    nodes = graph.get('nodes', []) if isinstance(graph, dict) else []
    edges = graph.get('edges', []) if isinstance(graph, dict) else []
    node_map = {node.get('id'): node for node in nodes if isinstance(node, dict) and isinstance(node.get('id'), str)}
    if result_id not in node_map or node_map[result_id].get('type') != 'result':
        raise ValueError(f'Unknown result node: {result_id!r}')

    upstream: dict[str, list[str]] = defaultdict(list)
    for edge in edges:
        if isinstance(edge, dict) and edge.get('from') in node_map and edge.get('to') in node_map:
            upstream[edge['to']].append(edge['from'])

    visited: set[str] = set()
    queue = deque([result_id])
    while queue:
        current = queue.popleft()
        if current in visited:
            continue
        visited.add(current)
        queue.extend(upstream.get(current, []))

    reachable = tuple(sorted(visited))
    witness_ids = tuple(sorted(node_id for node_id in visited if node_map[node_id].get('type') == 'witness'))
    operation_ids = tuple(sorted(node_id for node_id in visited if node_map[node_id].get('type') == 'calculation_operation'))

    unresolved_markers = ('unresolved', 'disputed', 'pending', 'not_run', 'not_generated', 'rejected')
    unresolved = tuple(sorted(
        node_id for node_id in visited
        if any(marker in str(node_map[node_id].get('status', '')).lower() for marker in unresolved_markers)
    ))

    missing_manifests = []
    for operation_id in operation_ids:
        record = node_map[operation_id].get('record', {})
        if record.get('performed') is True:
            manifest = record.get('input_manifest')
            required = ('software_version', 'schema_version', 'parameters', 'input_record_ids', 'rule_versions')
            if not isinstance(manifest, dict) or any(key not in manifest for key in required):
                missing_manifests.append(operation_id)
            elif any(input_id not in node_map for input_id in manifest.get('input_record_ids', [])):
                missing_manifests.append(operation_id)

    return DependencyAssessment(
        result_id, reachable, witness_ids, operation_ids, unresolved,
        tuple(sorted(missing_manifests)),
    )


def dependency_assessment_to_dict(assessment: DependencyAssessment) -> dict[str, Any]:
    return {
        'result_id': assessment.result_id,
        'complete': assessment.complete,
        'reachable_node_ids': list(assessment.reachable_node_ids),
        'witness_ids': list(assessment.witness_ids),
        'operation_ids': list(assessment.operation_ids),
        'unresolved_node_ids': list(assessment.unresolved_node_ids),
        'missing_manifest_operation_ids': list(assessment.missing_manifest_operation_ids),
    }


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
