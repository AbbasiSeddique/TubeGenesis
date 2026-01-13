import { PipelineJob } from '../types/pipeline';

// Mock Data
const MOCK_JOBS: PipelineJob[] = [
    {
        id: 'job-1',
        name: 'Daily Tech News',
        createdAt: new Date().toISOString(),
        status: 'success',
        nodes: [],
        edges: []
    },
    {
        id: 'job-2',
        name: 'History Documentary',
        createdAt: new Date().toISOString(),
        status: 'running',
        nodes: [],
        edges: []
    }
];

export interface IAutomationService {
    getJobs(): Promise<PipelineJob[]>;
    createJob(name: string): Promise<PipelineJob>;
}

class MockAutomationService implements IAutomationService {
    async getJobs(): Promise<PipelineJob[]> {
        return new Promise((resolve) => {
            console.log('Fetching MOCK jobs...');
            setTimeout(() => resolve(MOCK_JOBS), 800);
        });
    }

    async createJob(name: string): Promise<PipelineJob> {
        return new Promise((resolve) => {
            setTimeout(() => resolve({
                id: `job-${Date.now()}`,
                name,
                createdAt: new Date().toISOString(),
                status: 'idle',
                nodes: [],
                edges: []
            }), 500);
        });
    }
}

class RealAutomationService implements IAutomationService {
    private baseUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

    async getJobs(): Promise<PipelineJob[]> {
        const res = await fetch(`${this.baseUrl}/jobs`);
        if (!res.ok) throw new Error('Failed to fetch jobs');
        return res.json();
    }

    async createJob(name: string): Promise<PipelineJob> {
        const res = await fetch(`${this.baseUrl}/jobs`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ name })
        });
        if (!res.ok) throw new Error('Failed to create job');
        return res.json();
    }
}

// Singleton instances
export const mockService = new MockAutomationService();
export const realService = new RealAutomationService();

// Default export can be a hook or a factory
export const getService = (isMock: boolean) => isMock ? mockService : realService;
