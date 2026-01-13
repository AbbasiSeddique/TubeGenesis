from fastapi import APIRouter, HTTPException
from celery import chain
from app.worker import research_task, script_task, voice_task, video_task, subtitles_task
from app.models.agents import ResearchRequest, PipelineStatus, AgentStatus
from app.models.schemas import PipelineExecutionRequest, NodeType
import uuid
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/orchestrator/start", response_model=PipelineStatus)
def start_pipeline(request: ResearchRequest):
    job_id = str(uuid.uuid4())
    
    # Define the workflow chain
    workflow = chain(
        research_task.s(request.topic, job_id=job_id),
        script_task.s(),
        voice_task.s(),
        video_task.s(),
        subtitles_task.s()
    )
    
    # Start the workflow
    workflow.apply_async(task_id=job_id)
    
    return PipelineStatus(
        job_id=job_id,
        status=AgentStatus.PENDING,
        current_step="research"
    )

@router.post("/pipeline/execute", response_model=PipelineStatus)
def execute_pipeline(request: PipelineExecutionRequest):
    """
    Dynamically build a Celery chain from the provided nodes and edges.
    Assumes a linear pipeline for V1.
    """
    job_id = str(uuid.uuid4())
    
    # Map node IDs to nodes for easy lookup
    node_map = {node.id: node for node in request.nodes}
    
    # Find the starting node (node with no incoming edges)
    # 1. Get all target node IDs
    target_ids = {edge.target for edge in request.edges}
    # 2. Start node is one involved in edges but not in target_ids
    # (Handling single node case as well)
    start_node = None
    if not request.edges and len(request.nodes) == 1:
         start_node = request.nodes[0]
    else:
        for node in request.nodes:
            if node.id not in target_ids:
                start_node = node
                break
    
    if not start_node:
        raise HTTPException(status_code=400, detail="Invalid pipeline: No start node found or cyclic.")

    # Build the task list by traversing edges
    task_chain = []
    current_node = start_node
    
    # Helper to mapping node type to celery task signature
    def get_task_signature(node):
        if node.type == NodeType.RESEARCH:
            # Research task needs the 'topic' argument directly
            topic = node.data.get("topic")
            if not topic:
                raise ValueError("Research node requires 'topic'")
            return research_task.s(topic, job_id=job_id)
        elif node.type == NodeType.SCRIPT:
            return script_task.s()
        elif node.type == NodeType.VOICE:
            return voice_task.s()
        elif node.type == NodeType.VIDEO:
            return video_task.s()
        elif node.type == NodeType.SUBTITLES:
            return subtitles_task.s()
        else:
             raise ValueError(f"Unknown node type: {node.type}")

    # Traverse
    visited = set()
    while current_node:
        if current_node.id in visited:
            raise HTTPException(status_code=400, detail="Cyclic dependency detected")
        visited.add(current_node.id)
        
        try:
            sig = get_task_signature(current_node)
            task_chain.append(sig)
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
            
        # Find next node
        next_edges = [e for e in request.edges if e.source == current_node.id]
        if not next_edges:
            break
        # For V1 linear pipeline, take the first edge
        next_node_id = next_edges[0].target
        current_node = node_map.get(next_node_id)

    if not task_chain:
         raise HTTPException(status_code=400, detail="Empty pipeline")

    # execute chain
    pipeline = chain(*task_chain)
    pipeline.apply_async(task_id=job_id)

    return PipelineStatus(
        job_id=job_id,
        status=AgentStatus.PENDING,
        current_step=start_node.type
    )

@router.get("/orchestrator/status/{job_id}", response_model=PipelineStatus)
def get_pipeline_status(job_id: str):
    from app.core.celery_app import celery_app
    from app.models.agents import AgentStatus
    
    task_result = celery_app.AsyncResult(job_id)
    state = task_result.state
    
    current_status = AgentStatus.RUNNING
    if state == 'SUCCESS':
        current_status = AgentStatus.COMPLETED
    elif state == 'FAILURE':
        current_status = AgentStatus.FAILED
    elif state == 'PENDING':
        current_status = AgentStatus.PENDING
        
    return PipelineStatus(
        job_id=job_id,
        status=current_status,
        current_step="processing" if current_status == AgentStatus.RUNNING else "finished"
    )
