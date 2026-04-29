import logging
from .models import SecurityLog

logger = logging.getLogger('security')

def log_security_event(utilisateur, action, ip_address, details=""):
    """Log security events to both database and file"""
    try:
        # Save to database
        SecurityLog.objects.create(
            utilisateur_concerne=utilisateur,
            action=action,
            adresse_ip=ip_address,
            details=details
        )
        # Save to file
        logger.info(f"User: {utilisateur} | Action: {action} | IP: {ip_address} | Details: {details}")
    except Exception as e:
        logger.error(f"Failed to log security event: {e}")