import { memo } from 'react';
import { Handle, Position, NodeProps } from 'reactflow';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Label } from '@/components/ui/label';
import { Input } from '@/components/ui/input';

const ProcessNode = ({ data, isConnectable }: NodeProps) => {
    return (
        <Card className="min-w-[200px] border-2 shadow-sm">
            <Handle
                type="target"
                position={Position.Top}
                isConnectable={isConnectable}
                className="w-3 h-3 bg-primary"
            />
            <CardHeader className="p-3 pb-0">
                <CardTitle className="text-sm font-bold uppercase tracking-wider text-muted-foreground">
                    {data.label}
                </CardTitle>
            </CardHeader>
            <CardContent className="p-3">
                {data.type === 'research' && (
                    <div className="grid w-full max-w-sm items-center gap-1.5">
                        <Label htmlFor="topic" className="text-xs">Topic</Label>
                        <Input
                            id="topic"
                            placeholder="Enter topic..."
                            className="h-8 text-xs"
                            defaultValue={data.topic}
                            onChange={(evt) => data.topic = evt.target.value} // Direct mutation is naughty but works for simple cases, better to use updateNodeData
                        />
                    </div>
                )}
                {data.type !== 'research' && (
                    <p className="text-xs text-muted-foreground">Automatic processing</p>
                )}
            </CardContent>
            <Handle
                type="source"
                position={Position.Bottom}
                isConnectable={isConnectable}
                className="w-3 h-3 bg-primary"
            />
        </Card>
    );
};

export default memo(ProcessNode);
