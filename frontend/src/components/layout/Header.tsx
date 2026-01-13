'use client';

import { MobileSidebar } from './Sidebar';
import { ApiToggle } from '../shared/ApiToggle';

export function Header() {
    return (
        <div className="flex items-center p-4 border-b">
            <MobileSidebar />
            <div className="flex w-full justify-between items-center ml-2 md:ml-0">
                <h1 className="text-xl font-bold">Dashboard</h1>
                <div className="flex items-center space-x-4">
                    <ApiToggle />
                </div>
            </div>
        </div>
    );
}
