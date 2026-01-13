import { Button } from "@/components/ui/button";
import { Download, Upload } from "lucide-react";

interface ActionButtonProps {
    status: "pending" | "running" | "completed" | "failed";
    outputUrl?: string; // This would be the local file path or a served URL
}

export function PipelineActionButton({ status, outputUrl }: ActionButtonProps) {
    if (status === "completed") {
        // CHANGE: Removed Upload button, replaced with Download Video
        return (
            <Button
                className="w-full bg-green-600 hover:bg-green-700"
                onClick={() => window.open(outputUrl || '#', '_blank')}
            >
                <Download className="mr-2 h-4 w-4" />
                Download Video
            </Button>
        );
    }

    // Fallback state (disabled or processing)
    return (
        <Button disabled className="w-full">
            {status === "running" ? "Processing..." : "Waiting"}
        </Button>
    );
}
