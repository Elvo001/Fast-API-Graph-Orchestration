from fastapi import FastAPI
import strawberry
from strawberry.fastapi import GraphQLRouter
from typing import Optional, List

@strawberry.type
class Workflow:
    id: int
    name: str
    status: str

workflows: List[Workflow] = [
    Workflow(id=1, name="Data Ingestion", status="Running"),
    Workflow(id=2, name="Model Evaluation", status="Completed"),
    Workflow(id=3, name="Deployment Monitoring", status="Queued"),
]

@strawberry.type
class Query:
    @strawberry.field
    def get_workflows(self) -> List[Workflow]:
        return workflows

    @strawberry.field
    def get_workflow(self, id: int) -> Optional[Workflow]:
        return next((w for w in workflows if w.id == id), None)

@strawberry.type
class Mutation:
    @strawberry.mutation
    def update_workflow_status(self, id: int, new_status: str) -> Optional[Workflow]:
        for wf in workflows:
            if wf.id == id:
                wf.status = new_status
                return wf
        return None

schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)

app = FastAPI(title="FastAPI GraphQL Demo (Strawberry)")
app.include_router(graphql_app, prefix="/graphql")
# Run with: uvicorn main:app --reload
