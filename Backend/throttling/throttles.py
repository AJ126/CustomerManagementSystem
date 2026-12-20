from rest_framework.throttling import SimpleRateThrottle

class CustomUserThrottle(SimpleRateThrottle):
    scope = "custom_user"
    def get_cache_key(self, request, view):
        if not request.user.is_authenticated:
            return None
        return self.cache_format % {"scope": self.scope, "ident": request.user.pk}

# OTP throttle
class OTPThrottle(SimpleRateThrottle):
    scope = "otp"
    def get_cache_key(self, request, view):
        ip_address = self.get_ident(request)
        return self.cache_format % {"scope": self.scope, "ident": ip_address}
    
#3 subscription throttle
class SubscriptionThrottle(SimpleRateThrottle):
    scope = "subscription"
    def get_cache_key(self, request, view):
        if not request.user.is_authenticated:
            return None
        return self.cache_format % {"scope": self.scope, "ident": request.user.pk}
    def get_rate(self):
        user = self.request.user
        if user.subscription_plan == "premium":
            return "100/minute"
        
        elif user.subscription_plan == "silver":
            return "50/minute"
        
        return "10/minute"