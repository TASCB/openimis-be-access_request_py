"""Binds this module's adapter to ``approval_service.finalized``."""
import logging

logger = logging.getLogger(__name__)


def bind_service_signals():
    try:
        from core.service_signals import ServiceSignalBindType
        from core.signals import bind_service_signal
        from access_request.approval_adapter import AccessRequestApprovalAdapter
        bind_service_signal(
            'approval_service.finalized',
            AccessRequestApprovalAdapter.on_finalized,
            bind_type=ServiceSignalBindType.AFTER,
        )
    except Exception as exc:
        # approval module may be absent in some deployments — degrade gracefully.
        logger.warning("access_request: approval-engine binding skipped (%s)", exc)
