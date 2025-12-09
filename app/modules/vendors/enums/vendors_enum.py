from enum import Enum

class VendorStatus(str, Enum):
    PENDING = "Pending"
    VERIFIED = "Verified"
    REJECTED = "Rejected"

class SubscriptionPlan(str, Enum):
    TRIAL = "Trial"
    BASIC = "Basic"
    PREMIUM = "Premium"