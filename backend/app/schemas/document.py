"""Document schemas"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from uuid import UUID
from decimal import Decimal


# Document Category Schemas
class DocumentCategoryBase(BaseModel):
    """Base document category schema"""
    name: str
    slug: str
    description: Optional[str] = None
    color: str = "#6B7280"
    icon: Optional[str] = None


class DocumentCategoryResponse(DocumentCategoryBase):
    """Document category response"""
    id: UUID
    parent_id: Optional[UUID] = None
    sort_order: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


# Document Schemas
class DocumentBase(BaseModel):
    """Base document schema"""
    title: Optional[str] = None
    description: Optional[str] = None
    tags: Optional[List[str]] = None
    document_date: Optional[date] = None


class DocumentCreate(DocumentBase):
    """Document creation schema"""
    household_id: UUID
    category_id: Optional[UUID] = None


class DocumentUpdate(BaseModel):
    """Document update schema"""
    title: Optional[str] = None
    description: Optional[str] = None
    category_id: Optional[UUID] = None
    tags: Optional[List[str]] = None
    document_date: Optional[date] = None


class DocumentUploadResponse(BaseModel):
    """Document upload response"""
    id: UUID
    filename: str
    file_url: str
    file_size: int
    mime_type: str
    classification_status: str
    uploaded_at: datetime

    model_config = {"from_attributes": True}


class ClassificationMetadata(BaseModel):
    """Classification metadata from AI"""
    model: str
    tokens_used: Optional[int] = None
    processing_time: Optional[float] = None


class ExtractedData(BaseModel):
    """Extracted metadata from document"""
    amount: Optional[Decimal] = None
    date: Optional[date] = None
    merchant: Optional[str] = None
    items: Optional[List[dict]] = None
    total: Optional[Decimal] = None
    tax: Optional[Decimal] = None
    payment_method: Optional[str] = None


class DocumentResponse(DocumentBase):
    """Complete document response"""
    id: UUID
    household_id: UUID
    uploaded_by: UUID
    category_id: Optional[UUID] = None
    filename: str
    original_filename: str
    file_url: str
    file_size: int
    mime_type: str
    file_extension: Optional[str] = None
    classification_status: str
    confidence_score: Optional[Decimal] = None
    classification_metadata: dict = {}
    extracted_data: dict = {}
    uploaded_at: datetime
    updated_at: datetime
    is_deleted: bool

    # Related data
    category: Optional[DocumentCategoryResponse] = None
    uploaded_by_name: Optional[str] = None

    model_config = {"from_attributes": True}


class DocumentListResponse(BaseModel):
    """Document list response with pagination"""
    success: bool = True
    data: List[DocumentResponse]
    pagination: dict


class DocumentDetailResponse(BaseModel):
    """Single document detail response"""
    success: bool = True
    data: DocumentResponse


class DocumentClassifyRequest(BaseModel):
    """Request to trigger document classification"""
    force_reclassify: bool = False


class DocumentSearchRequest(BaseModel):
    """Document search request"""
    query: str = Field(..., min_length=1)
    category_id: Optional[UUID] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    limit: int = Field(default=20, ge=1, le=100)
