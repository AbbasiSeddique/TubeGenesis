'use client';

import { useCallback, useMemo } from 'react';
import ReactFlow, {
    Controls,
    Background,
    useNodesState,
    useEdgesState,
    addEdge,
    Connection,
    Edge,
    NodeTypes,
    Node
} from 'reactflow';
import 'reactflow/dist/style.css';
import { ScriptNode } from './components/CustomNodes/ScriptNode';

const initialNodes: Node[] = [
    {
        id: '1',
        data: { label: 'Start: Topic Input' },
        position: { x: 250, y: 50 },
        type: 'input',
    },
    {
        id: '2',
        type: 'scriptNode',
        position: { x: 250, y: 150 },
        data: {
            label: 'Generate Script',
            status: 'idle',
            config: { model: 'GPT-4-Turbo' }
        },
    },
];

export default function PipelineEditor() {
    const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
    const [edges, setEdges, onEdgesChange] = useEdgesState([]);

    const nodeTypes = useMemo<NodeTypes>(() => ({
        scriptNode: ScriptNode,
    }), []);

    const onConnect = useCallback(
        (params: Connection | Edge) => setEdges((eds) => addEdge(params, eds)),
        [setEdges]
    );

    return (
        <div className="h-[calc(100vh-100px)] border rounded-lg overflow-hidden bg-background">
            <ReactFlow
                nodes={nodes}
                edges={edges}
                onNodesChange={onNodesChange}
                onEdgesChange={onEdgesChange}
                onConnect={onConnect}
                nodeTypes={nodeTypes}
                fitView
            >
                <Background />
                <Controls />
            </ReactFlow>
        </div>
    );
}
