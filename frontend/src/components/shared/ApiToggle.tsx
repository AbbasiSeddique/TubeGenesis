'use client';

import { Switch } from "@/components/ui/switch";
import { Label } from "@/components/ui/label";
import { useAppStore } from "@/lib/store/useAppStore";
import { Badge } from "@/components/ui/badge";

export function ApiToggle() {
    const { isMockMode, toggleApiMode } = useAppStore();

    return (
        <div className="flex items-center space-x-2 border p-1.5 rounded-lg bg-card">
            <Switch
                id="api-mode"
                checked={!isMockMode}
                onCheckedChange={toggleApiMode}
            />
            <Label htmlFor="api-mode" className="text-xs font-medium cursor-pointer flex items-center gap-2">
                API Mode:
                <Badge variant={isMockMode ? "secondary" : "default"}>
                    {isMockMode ? 'MOCK' : 'REAL'}
                </Badge>
            </Label>
        </div>
    );
}
