from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from enum import Enum

class NodeType(str, Enum):
    RESEARCH = "research"
    SCRIPT = "script"
    VOICE = "voice"
    VIDEO = "video"
    SUBTITLES = "subtitles"

class PipelineNode(BaseModel):
    id: str
    type: NodeType
    data: Dict[str, Any] = Field(default_factory=dict)
    position: Dict[str, float] = Field(default_factory=dict) # For React Flow UI persistence

class PipelineEdge(BaseModel):
    id: str
    source: str
    target: str

class PipelineExecutionRequest(BaseModel):
    nodes: List[PipelineNode]
    edges: List[PipelineEdge]
