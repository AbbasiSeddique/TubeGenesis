export default function DashboardPage() {
    return (
        <div>
            <h2 className="text-3xl font-bold tracking-tight">Welcome back!</h2>
            <p className="text-muted-foreground">
                Here is an overview of your automation pipelines.
            </p>

            <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4 mt-8">
                {/* Placeholder Stats */}
                <div className="p-6 bg-card rounded-xl border shadow-sm">
                    <div className="text-sm font-medium text-muted-foreground">Total Jobs</div>
                    <div className="text-2xl font-bold">12</div>
                </div>
                <div className="p-6 bg-card rounded-xl border shadow-sm">
                    <div className="text-sm font-medium text-muted-foreground">Active Pipelines</div>
                    <div className="text-2xl font-bold">3</div>
                </div>
                <div className="p-6 bg-card rounded-xl border shadow-sm">
                    <div className="text-sm font-medium text-muted-foreground">Videos Generated</div>
                    <div className="text-2xl font-bold">24</div>
                </div>
            </div>
        </div>
    );
}
