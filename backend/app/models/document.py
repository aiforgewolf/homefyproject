"""Document models"""

from sqlalchemy import Column, String, Integer, Boolean, DateTime, Date, ForeignKey, Text, ARRAY, DECIMAL, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from ..core.database import Base


class Document(Base):
    """Document model for uploaded files"""

    __tablename__ = "documents"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    household_id = Column(UUID(as_uuid=True), ForeignKey("households.id", ondelete="CASCADE"), nullable=False, index=True)
    uploaded_by = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="SET NULL"), nullable=False, index=True)
    category_id = Column(UUID(as_uuid=True), ForeignKey("document_categories.id", ondelete="SET NULL"), nullable=True, index=True)

    # File information
    filename = Column(String(255), nullable=False)
    original_filename = Column(String(255), nullable=False)
    file_url = Column(Text, nullable=False)
    file_size = Column(Integer, nullable=False)
    mime_type = Column(String(100), nullable=False)
    file_extension = Column(String(10), nullable=True)

    # Classification
    classification_status = Column(
        String(50),
        default="pending",
        nullable=False,
        index=True
    )  # pending, processing, ready, failed, needs_review
    confidence_score = Column(DECIMAL(5, 4), nullable=True)  # 0.0000 to 1.0000
    classification_metadata = Column(Text, default="{}", nullable=False)  # JSON as text

    # Extracted metadata (for receipts, bills, etc.)
    extracted_data = Column(Text, default="{}", nullable=False)  # JSON as text

    # Organization
    title = Column(String(255), nullable=True)
    description = Column(Text, nullable=True)
    tags = Column(ARRAY(Text), nullable=True)

    # Date information
    document_date = Column(Date, nullable=True, index=True)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False, index=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)

    # Soft delete
    is_deleted = Column(Boolean, default=False, nullable=False, index=True)
    deleted_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    household = relationship("Household", back_populates="documents")
    uploaded_by_user = relationship("User", back_populates="uploaded_documents", foreign_keys=[uploaded_by])
    category = relationship("DocumentCategory", back_populates="documents")
    embeddings = relationship("DocumentEmbedding", back_populates="document", cascade="all, delete-orphan")
    shares = relationship("DocumentShare", back_populates="document", cascade="all, delete-orphan")
    linked_tasks = relationship("Task", back_populates="linked_document")
    linked_expenses = relationship("Expense", back_populates="receipt_document")

    def __repr__(self):
        return f"<Document(id={self.id}, filename={self.filename}, status={self.classification_status})>"


class DocumentEmbedding(Base):
    """Vector embeddings for semantic search"""

    __tablename__ = "document_embeddings"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    document_id = Column(UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    # Note: pgvector column would be defined as: embedding = Column(Vector(1536))
    # For now, storing as text (requires pgvector extension)
    embedding = Column(Text, nullable=True)  # Will be Vector(1536) with pgvector
    content_text = Column(Text, nullable=True)
    chunk_index = Column(Integer, default=0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    document = relationship("Document", back_populates="embeddings")

    def __repr__(self):
        return f"<DocumentEmbedding(id={self.id}, document_id={self.document_id})>"


class DocumentShare(Base):
    """Document sharing permissions"""

    __tablename__ = "document_shares"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    document_id = Column(UUID(as_uuid=True), ForeignKey("documents.id", ondelete="CASCADE"), nullable=False, index=True)
    shared_with_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    shared_by_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    permission = Column(String(50), default="view", nullable=False)  # view, edit
    expires_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationships
    document = relationship("Document", back_populates="shares")

    def __repr__(self):
        return f"<DocumentShare(id={self.id}, document_id={self.document_id})>"
