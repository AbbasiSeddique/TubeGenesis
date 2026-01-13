import { create } from 'zustand';

interface AppState {
    isMockMode: boolean;
    toggleApiMode: () => void;
}

export const useAppStore = create<AppState>((set) => ({
    isMockMode: true, // Default to Mock for development
    toggleApiMode: () => set((state) => ({ isMockMode: !state.isMockMode })),
}));
