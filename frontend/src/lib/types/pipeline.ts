export type NodeStatus = 'idle' | 'running' | 'success' | 'error';

export interface BaseNodeData {
    label: string;
    status: NodeStatus;
    config: Record<string, any>;
    onRetry?: () => void;
}

export interface PipelineJob {
    id: string;
    name: string;
    createdAt: string;
    status: NodeStatus;
    nodes: any[]; // React Flow nodes
    edges: any[]; // React Flow edges
}
