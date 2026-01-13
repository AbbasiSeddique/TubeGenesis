"use client";

import React, { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { pipelineService } from '@/lib/api';
import { toast } from 'sonner';
import { Loader2, Video, Download } from 'lucide-react';

export default function SinglePageApp() {
  const [topic, setTopic] = useState('');
  const [isRunning, setIsRunning] = useState(false);
  const [status, setStatus] = useState<string>('idle'); // idle, running, completed
  const [jobId, setJobId] = useState<string | null>(null);
  const [videoPath, setVideoPath] = useState<string | null>(null);

  const handleGenerate = async () => {
    if (!topic) {
      toast.error("Please enter a topic");
      return;
    }

    setIsRunning(true);
    setStatus('running');
    try {
      // Construct the standard pipeline payload, but hidden from user
      const payload = {
        nodes: [
          { id: '1', type: 'research', data: { topic: topic }, position: { x: 0, y: 0 } },
          { id: '2', type: 'script', data: {}, position: { x: 0, y: 0 } },
          { id: '3', type: 'voice', data: {}, position: { x: 0, y: 0 } },
          { id: '4', type: 'video', data: {}, position: { x: 0, y: 0 } },
          { id: '5', type: 'subtitles', data: {}, position: { x: 0, y: 0 } },
        ],
        edges: [
          { id: 'e1-2', source: '1', target: '2' },
          { id: 'e2-3', source: '2', target: '3' },
          { id: 'e3-4', source: '3', target: '4' },
          { id: 'e4-5', source: '4', target: '5' },
        ]
      };

      const result = await pipelineService.executePipeline(payload);
      setJobId(result.job_id);
      toast.success("Generation started! This make take a minute...");

      // Poll for status
      const interval = setInterval(async () => {
        try {
          const statusRes = await pipelineService.getPipelineStatus(result.job_id);
          if (statusRes.status === 'completed' || statusRes.status === 'failed') {
            clearInterval(interval);
            setIsRunning(false);
            setStatus(statusRes.status);

            if (statusRes.status === 'completed') {
              // In a real app we would get the URL from the backend response explicitly
              // For now we assume the standard output path
              setVideoPath(`/output/${result.job_id}.mp4`); // This is symbolic, browser can't access c:/output directly.
            }
          }
        } catch (e) {
          console.error("Polling error", e);
        }
      }, 3000);

    } catch (error: any) {
      console.error(error);
      toast.error("Failed to start: " + (error.response?.data?.detail || error.message));
      setIsRunning(false);
      setStatus('idle');
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-900 to-slate-900 flex items-center justify-center p-4">
      <Card className="w-full max-w-lg border-slate-700 bg-slate-800/90 text-slate-100 shadow-2xl backdrop-blur-md">
        <CardHeader className="text-center">
          <div className="mx-auto bg-indigo-500/20 p-3 rounded-full w-fit mb-4">
            <Video className="w-8 h-8 text-indigo-400" />
          </div>
          <CardTitle className="text-2xl font-bold">AI Video Generator</CardTitle>
          <CardDescription className="text-slate-400">
            Enter a topic and let AI generate a viral short video for you.
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className="space-y-2">
            <Label htmlFor="topic">Video Topic</Label>
            <Input
              id="topic"
              placeholder="e.g. History of Coffee, Mars Colonization..."
              className="bg-slate-900/50 border-slate-700 text-white placeholder:text-slate-500 focus-visible:ring-indigo-500"
              value={topic}
              onChange={(e) => setTopic(e.target.value)}
              disabled={isRunning}
            />
          </div>

          {status === 'idle' && (
            <Button
              onClick={handleGenerate}
              className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-6 text-lg transition-all"
              disabled={!topic}
            >
              Generate Video
            </Button>
          )}

          {status === 'running' && (
            <div className="space-y-4 text-center py-4">
              <div className="flex justify-center">
                <Loader2 className="h-10 w-10 animate-spin text-indigo-400" />
              </div>
              <p className="text-slate-300 animate-pulse">
                Analyzing topic... Writing script... Synthesizing voice... Editing...
              </p>
            </div>
          )}

          {status === 'completed' && (
            <div className="space-y-4">
              <div className="p-4 bg-green-500/20 border border-green-500/30 rounded-lg text-center">
                <p className="text-green-300 font-semibold mb-2">Video Generated Successfully!</p>
                <p className="text-xs text-slate-400 mb-4">Job ID: {jobId}</p>
                <Button className="w-full bg-green-600 hover:bg-green-700" onClick={() => toast.info(`File saved to c:/output/${jobId}.mp4`)}>
                  <Download className="mr-2 h-4 w-4" />
                  Download Video (Saved Locally)
                </Button>
              </div>
              <Button variant="ghost" className="w-full" onClick={() => { setStatus('idle'); setTopic(''); }}>
                Create Another
              </Button>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
