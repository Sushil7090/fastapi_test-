import uuid
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field, EmailStr


# ------------------------
# Phone Verification Schemas
# ------------------------

class PhoneVerificationStartRequest(BaseModel):
    phone: str = Field(..., pattern=r"^\+91[6-9]\d{9}$")

class PhoneVerificationStartResponseData(BaseModel):
    sessionId: str
    phone: str
    otpExpiresAt: datetime

class PhoneVerificationStartResponse(BaseModel):
    success: bool = True
    message: str = "OTP sent successfully"
    data: PhoneVerificationStartResponseData


# ------------------------
# OTP Verification Schema
# ------------------------

class OTPVerifyRequest(BaseModel):
    sessionId: str
    otp: str = Field(..., min_length=6, max_length=6)


# ------------------------
# Profile Completion Schema
# ------------------------

class AddressSchema(BaseModel):
    street: str
    city: str
    state: str
    pincode: str
    country: str = "India"

class CompleteProfileRequest(BaseModel):
    sessionId: str
    name: str
    address: AddressSchema
    email: Optional[EmailStr] = None


# ------------------------
# User + Auth Response Schemas
# ------------------------

class UserSchema(BaseModel):
    id: uuid.UUID
    phone: str
    name: str
    email: Optional[EmailStr] = None
    is_phone_verified: bool
    is_email_verified: bool
    address: AddressSchema
    account_status: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    last_login_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class TokenData(BaseModel):
    accessToken: str
    refreshToken: str
    user: UserSchema

class AuthSuccessResponse(BaseModel):
    success: bool = True
    message: str
    data: TokenData


# ------------------------
# Refresh Token Request
# ------------------------

class RefreshTokenRequest(BaseModel):
    refreshToken: str
