import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

export const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export interface PipelineNode {
    id: string;
    type: string;
    data: Record<string, any>;
    position: { x: number; y: number };
}

export interface PipelineEdge {
    id: string;
    source: string;
    target: string;
}

export interface PipelineExecutionRequest {
    nodes: PipelineNode[];
    edges: PipelineEdge[];
}

export const pipelineService = {
    executePipeline: async (pipeline: PipelineExecutionRequest) => {
        const response = await api.post('/pipeline/execute', pipeline);
        return response.data;
    },

    getPipelineStatus: async (jobId: string) => {
        const response = await api.get(`/orchestrator/status/${jobId}`);
        return response.data;
    }
};
