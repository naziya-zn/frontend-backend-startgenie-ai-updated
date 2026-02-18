"""
Blueprint Models
Pydantic models for startup blueprint data
"""

from pydantic import BaseModel, Field, GetJsonSchemaHandler
from pydantic.json_schema import JsonSchemaValue
from typing import Optional, List, Dict, Any
from datetime import datetime
from bson import ObjectId
from enum import Enum


# -----------------------------
# Custom ObjectId for Pydantic v2
# -----------------------------
class PyObjectId(ObjectId):
    """Custom ObjectId type for Pydantic v2"""

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if isinstance(v, ObjectId):
            return v
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(
        cls, core_schema, handler: GetJsonSchemaHandler
    ) -> JsonSchemaValue:
        json_schema = handler(core_schema)
        json_schema.update(type="string")
        return json_schema


# -----------------------------
# Enum
# -----------------------------
class BlueprintStatus(str, Enum):
    """Blueprint generation status"""
    PENDING = "pending"
    GENERATING = "generating"
    COMPLETED = "completed"
    FAILED = "failed"


# -----------------------------
# Section Models
# -----------------------------
class StartupOverview(BaseModel):
    suggested_names: List[str] = Field(default_factory=list)
    industry: Optional[str] = None
    problem_statement: Optional[str] = None
    solution: Optional[str] = None
    unique_value_proposition: Optional[str] = None


class MarketAnalysis(BaseModel):
    target_audience: Optional[str] = None
    market_size: Optional[str] = None
    market_demand: Optional[str] = None
    industry_trends: List[str] = Field(default_factory=list)
    competitors: List[Dict[str, Any]] = Field(default_factory=list)


class BusinessModel(BaseModel):
    revenue_streams: List[str] = Field(default_factory=list)
    pricing_strategy: Optional[str] = None
    customer_acquisition: Optional[str] = None


class SWOTAnalysis(BaseModel):
    strengths: List[str] = Field(default_factory=list)
    weaknesses: List[str] = Field(default_factory=list)
    opportunities: List[str] = Field(default_factory=list)
    threats: List[str] = Field(default_factory=list)


class BudgetEstimation(BaseModel):
    initial_setup_cost: Optional[float] = None
    monthly_operational_expenses: Optional[float] = None
    technology_cost: Optional[float] = None
    marketing_cost: Optional[float] = None
    breakdown: Dict[str, float] = Field(default_factory=dict)


class FundingInvestment(BaseModel):
    funding_options: List[str] = Field(default_factory=list)
    government_schemes: List[Dict[str, Any]] = Field(default_factory=list)
    investor_readiness_tips: List[str] = Field(default_factory=list)


class LegalCompliance(BaseModel):
    business_registration_type: Optional[str] = None
    required_licenses: List[str] = Field(default_factory=list)
    taxation_basics: Optional[str] = None
    compliance_checklist: List[str] = Field(default_factory=list)


class GoToMarketStrategy(BaseModel):
    launch_plan: Optional[str] = None
    marketing_channels: List[str] = Field(default_factory=list)
    risks: List[str] = Field(default_factory=list)
    mitigation_strategies: List[str] = Field(default_factory=list)


class ActionRoadmap(BaseModel):
    months_0_3: List[str] = Field(default_factory=list)
    months_3_6: List[str] = Field(default_factory=list)
    months_6_12: List[str] = Field(default_factory=list)


# -----------------------------
# Blueprint Content
# -----------------------------
class BlueprintContent(BaseModel):
    startup_overview: Optional[StartupOverview] = None
    market_analysis: Optional[MarketAnalysis] = None
    business_model: Optional[BusinessModel] = None
    swot_analysis: Optional[SWOTAnalysis] = None
    budget_estimation: Optional[BudgetEstimation] = None
    funding_investment: Optional[FundingInvestment] = None
    legal_compliance: Optional[LegalCompliance] = None
    go_to_market_strategy: Optional[GoToMarketStrategy] = None
    action_roadmap: Optional[ActionRoadmap] = None
    export_summary: Optional[str] = None


# -----------------------------
# Request Models
# -----------------------------
class BlueprintCreate(BaseModel):
    startup_idea: str = Field(..., min_length=10, max_length=1000)
    additional_context: Optional[Dict[str, Any]] = None


class BlueprintUpdate(BaseModel):
    content: Optional[BlueprintContent] = None
    status: Optional[BlueprintStatus] = None


# -----------------------------
# DB Model
# -----------------------------
class BlueprintInDB(BaseModel):
    id: Optional[PyObjectId] = Field(default_factory=PyObjectId, alias="_id")
    user_id: str
    startup_idea: str
    content: Optional[BlueprintContent] = None
    status: BlueprintStatus = BlueprintStatus.PENDING
    generation_time: Optional[float] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = {
        "populate_by_name": True,
        "arbitrary_types_allowed": True,
        "json_encoders": {ObjectId: str},
    }


# -----------------------------
# Response Model
# -----------------------------
class BlueprintResponse(BaseModel):
    id: str = Field(..., alias="_id")
    user_id: str
    startup_idea: str
    content: Optional[BlueprintContent] = None
    status: BlueprintStatus
    generation_time: Optional[float] = None
    created_at: datetime
    updated_at: datetime

    model_config = {
        "populate_by_name": True,
        "json_encoders": {ObjectId: str},
    }