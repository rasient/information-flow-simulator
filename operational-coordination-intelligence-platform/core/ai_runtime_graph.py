
def generate_runtime_graph(prompt: str):
    return {
        "nodes": [
            {"name": "Healthcare", "type": "healthcare"},
            {"name": "Energy Grid", "type": "energy"},
            {"name": "Transport", "type": "transport"},
            {"name": "Government", "type": "governance"}
        ],
        "dependencies": [
            {"from": "Healthcare", "to": "Energy Grid", "weight": 0.95},
            {"from": "Healthcare", "to": "Transport", "weight": 0.80}
        ]
    }
