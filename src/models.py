from pydantic import BaseModel, Field
from typing import List, Optional, Any, Dict, Literal
from enum import Enum


class TransactionType(str, Enum):
    transfer = "transfer"
    payment = "payment"
    cash_in = "cash_in"
    cash_out = "cash_out"
    settlement = "settlement"
    refund = "refund"


class TransactionStatus(str, Enum):
    completed = "completed"
    failed = "failed"
    pending = "pending"
    reversed = "reversed"


# --- Response Enums ---
class EvidenceVerdict(str, Enum):
    consistent = "consistent"
    inconsistent = "inconsistent"
    insufficient_data = "insufficient_data"


class CaseType(str, Enum):
    wrong_transfer = "wrong_transfer"
    payment_failed = "payment_failed"
    refund_request = "refund_request"
    duplicate_payment = "duplicate_payment"
    merchant_settlement_delay = "merchant_settlement_delay"
    agent_cash_in_issue = "agent_cash_in_issue"
    phishing_or_social_engineering = "phishing_or_social_engineering"
    other = "other"


class Severity(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    critical = "critical"


class Department(str, Enum):
    customer_support = "customer_support"
    dispute_resolution = "dispute_resolution"
    payments_ops = "payments_ops"
    merchant_operations = "merchant_operations"
    agent_operations = "agent_operations"
    fraud_risk = "fraud_risk"


class TransactionHistoryEntry(BaseModel):
    transaction_id: str
    timestamp: str
    type: TransactionType
    amount: float
    counterparty: str
    status: TransactionStatus


class AnalyzeTicketRequest(BaseModel):
    ticket_id: str = Field(..., max_length=100)
    complaint: str = Field(
        ...,
        max_length=2000,
        description="Customer complaint. Max length enforced to prevent context exhaustion.",
    )
    language: Literal["en", "bn", "mixed"] | None = None
    channel: (
        Literal["in_app_chat", "call_center", "email", "merchant_portal", "field_agent"]
        | None
    ) = None
    user_type: Literal["customer", "merchant", "agent", "unknown"] | None = None
    campaign_context: Optional[str] = None
    transaction_history: Optional[List[TransactionHistoryEntry]] = Field(
        default_factory=list
    )
    metadata: Optional[Dict[str, Any]] = None


class AnalyzeTicketResponse(BaseModel):
    ticket_id: str
    relevant_transaction_id: Optional[str] = None
    evidence_verdict: EvidenceVerdict
    case_type: CaseType
    severity: Severity
    department: Department
    agent_summary: str = Field(
        description="Concise agent-ready summary of the case (1-2 sentences)."
    )
    recommended_next_action: str = Field(
        description="Suggested operational next step for the support agent. MUST respect safety rules."
    )
    customer_reply: str = Field(
        description="Safe official reply that respects all safety rules."
    )
    human_review_required: bool = Field(
        description="True for disputes, suspicious cases, high value cases, or ambiguous evidence."
    )
    confidence: Optional[float] = Field(None, ge=0.0, le=1.0)
    reason_codes: Optional[List[str]] = None
