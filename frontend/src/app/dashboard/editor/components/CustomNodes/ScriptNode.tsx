import { Handle, Position, NodeProps } from 'reactflow';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { FileText, Loader2, CheckCircle, AlertCircle } from 'lucide-react';
import { BaseNodeData } from '@/lib/types/pipeline';

const statusIcons = {
    idle: FileText,
    running: Loader2,
    success: CheckCircle,
    error: AlertCircle,
};

const statusColors = {
    idle: 'bg-slate-100 border-slate-200',
    running: 'bg-blue-50 border-blue-200 text-blue-700',
    success: 'bg-green-50 border-green-200 text-green-700',
    error: 'bg-red-50 border-red-200 text-red-700',
};

export const ScriptNode = ({ data }: NodeProps<BaseNodeData>) => {
    const StatusIcon = statusIcons[data.status] || FileText;

    return (
        <Card className={`w-64 border-2 shadow-sm ${data.status === 'running' ? 'animate-pulse border-blue-400' : ''
            }`}>
            <CardHeader className="flex flex-row items-center justify-between p-3 pb-2 space-y-0">
                <CardTitle className="text-sm font-bold flex items-center gap-2">
                    <StatusIcon className={`h-4 w-4 ${data.status === 'running' ? 'animate-spin' : ''}`} />
                    Script Gen
                </CardTitle>
                <Badge variant={data.status === 'error' ? 'destructive' : 'secondary'} className="text-[10px] px-1 py-0 h-5">
                    {data.status.toUpperCase()}
                </Badge>
            </CardHeader>

            <CardContent className="p-3 pt-0">
                <div className="text-xs text-muted-foreground mb-2">
                    Input: <span className="font-mono text-foreground">Topic</span>
                </div>

                <Handle type="target" position={Position.Top} className="w-3 h-3 bg-muted-foreground" />

                <div className="bg-muted/50 p-2 rounded text-xs font-mono break-all border">
                    Model: {data.config.model || 'GPT-4'}
                </div>

                <Handle type="source" position={Position.Bottom} className="w-3 h-3 bg-primary" />
            </CardContent>
        </Card>
    );
};
