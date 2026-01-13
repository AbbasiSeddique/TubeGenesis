"use client";

import React, { useState, useCallback, useRef } from 'react';
import ReactFlow, {
    ReactFlowProvider,
    addEdge,
    useNodesState,
    useEdgesState,
    Controls,
    Background,
    Connection,
    Edge,
    Node,
} from 'reactflow';
import 'reactflow/dist/style.css';

import { Button } from '@/components/ui/button';
import { Card, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import ProcessNode from '@/components/pipeline/ProcessNode';
import { pipelineService } from '@/lib/api';
import { toast } from 'sonner';

const nodeTypes = {
    processNode: ProcessNode,
};

const initialNodes: Node[] = [
    {
        id: '1',
        type: 'processNode',
        position: { x: 250, y: 5 },
        data: { label: 'Research', type: 'research', topic: 'AI Agents' },
    },
];

let id = 0;
const getId = () => `dndnode_${id++}`;

export default function PipelineEditor() {
    const reactFlowWrapper = useRef<HTMLDivElement>(null);
    const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
    const [edges, setEdges, onEdgesChange] = useEdgesState([]);
    const [reactFlowInstance, setReactFlowInstance] = useState<any>(null);
    const [isRunning, setIsRunning] = useState(false);

    const onConnect = useCallback(
        (params: Connection) => setEdges((eds) => addEdge(params, eds)),
        [setEdges]
    );

    const onDragOver = useCallback((event: React.DragEvent) => {
        event.preventDefault();
        event.dataTransfer.dropEffect = 'move';
    }, []);

    const onDrop = useCallback(
        (event: React.DragEvent) => {
            event.preventDefault();

            const type = event.dataTransfer.getData('application/reactflow');

            // check if the dropped element is valid
            if (typeof type === 'undefined' || !type) {
                return;
            }

            const position = reactFlowInstance.screenToFlowPosition({
                x: event.clientX,
                y: event.clientY,
            });
            const newNode: Node = {
                id: getId(),
                type: 'processNode',
                position,
                data: { label: `${type.charAt(0).toUpperCase() + type.slice(1)}`, type: type },
            };

            setNodes((nds) => nds.concat(newNode));
        },
        [reactFlowInstance, setNodes]
    );

    const handleRunPipeline = async () => {
        setIsRunning(true);
        try {
            // Prepare payload
            const payload = {
                nodes: nodes.map(n => ({
                    id: n.id,
                    type: n.data.type,
                    data: n.data,
                    position: n.position
                })),
                edges: edges.map(e => ({
                    id: e.id,
                    source: e.source,
                    target: e.target
                }))
            };

            const result = await pipelineService.executePipeline(payload);
            toast.success(`Pipeline started! Job ID: ${result.job_id}`);
        } catch (error: any) {
            console.error(error);
            toast.error("Failed to start pipeline: " + (error.response?.data?.detail || error.message));
        } finally {
            setIsRunning(false);
        }
    };

    return (
        <div className="dndflow w-full h-[calc(100vh-60px)] flex flex-col md:flex-row">
            <ReactFlowProvider>
                <div className="sidebar w-full md:w-64 p-4 border-r bg-muted/20 flex flex-col gap-4">
                    <Card>
                        <CardHeader className="p-4">
                            <CardTitle className="text-lg">Nodes</CardTitle>
                            <CardDescription>Drag nodes to the canvas</CardDescription>
                        </CardHeader>
                    </Card>

                    <div className="flex flex-col gap-2">
                        <div className="p-2 border rounded bg-background cursor-grab" onDragStart={(event) => event.dataTransfer.setData('application/reactflow', 'research')} draggable>
                            Research Agent
                        </div>
                        <div className="p-2 border rounded bg-background cursor-grab" onDragStart={(event) => event.dataTransfer.setData('application/reactflow', 'script')} draggable>
                            Script Writer
                        </div>
                        <div className="p-2 border rounded bg-background cursor-grab" onDragStart={(event) => event.dataTransfer.setData('application/reactflow', 'voice')} draggable>
                            Voice Generator
                        </div>
                        <div className="p-2 border rounded bg-background cursor-grab" onDragStart={(event) => event.dataTransfer.setData('application/reactflow', 'video')} draggable>
                            Video Composer
                        </div>
                        <div className="p-2 border rounded bg-background cursor-grab" onDragStart={(event) => event.dataTransfer.setData('application/reactflow', 'subtitles')} draggable>
                            Subtitle Generator
                        </div>
                    </div>

                    <Button size="lg" className="mt-auto w-full" onClick={handleRunPipeline} disabled={isRunning}>
                        {isRunning ? "Starting..." : "Run Pipeline"}
                    </Button>
                </div>

                <div className="reactflow-wrapper flex-grow h-full" ref={reactFlowWrapper}>
                    <ReactFlow
                        nodes={nodes}
                        edges={edges}
                        onNodesChange={onNodesChange}
                        onEdgesChange={onEdgesChange}
                        onConnect={onConnect}
                        onInit={setReactFlowInstance}
                        onDrop={onDrop}
                        onDragOver={onDragOver}
                        nodeTypes={nodeTypes}
                        fitView
                    >
                        <Controls />
                        <Background />
                    </ReactFlow>
                </div>
            </ReactFlowProvider>
        </div>
    );
}
