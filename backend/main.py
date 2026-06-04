from collections import defaultdict

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class PipelinePayload(BaseModel):
    nodes: list[dict]
    edges: list[dict]


@app.get('/')
def read_root():
    return {'Ping': 'Pong'}


def is_dag(nodes: list[dict], edges: list[dict]) -> bool:
    adjacency = defaultdict(list)
    known_nodes = {node.get('id') for node in nodes if node.get('id')}

    for edge in edges:
        source = edge.get('source')
        target = edge.get('target')

        if not source or not target:
            continue

        adjacency[source].append(target)
        known_nodes.add(source)
        known_nodes.add(target)

    visit_state = {}

    def dfs(node_id: str) -> bool:
        state = visit_state.get(node_id, 0)
        if state == 1:
            return False
        if state == 2:
            return True

        visit_state[node_id] = 1

        for neighbor in adjacency[node_id]:
            if not dfs(neighbor):
                return False

        visit_state[node_id] = 2
        return True

    return all(dfs(node_id) for node_id in known_nodes if visit_state.get(node_id, 0) == 0)


@app.post('/pipelines/parse')
def parse_pipeline(payload: PipelinePayload):
    return {
        'num_nodes': len(payload.nodes),
        'num_edges': len(payload.edges),
        'is_dag': is_dag(payload.nodes, payload.edges),
    }
