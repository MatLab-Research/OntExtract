"""Shared owner/admin authorization for document processing."""

from app import db
from app.models.experiment import Experiment
from app.services.base_service import NotFoundError, PermissionError


class DocumentAccessService:
    """Authorize changes against the root document and optional experiment."""

    @staticmethod
    def require_edit(document, actor, experiment_id=None):
        if not actor or not actor.can_edit_resource(document.get_root_document()):
            raise PermissionError('Permission denied')
        if experiment_id in (None, ''):
            return
        try:
            experiment = db.session.get(Experiment, int(experiment_id))
        except (TypeError, ValueError) as exc:
            raise NotFoundError('Experiment not found') from exc
        if not experiment:
            raise NotFoundError('Experiment not found')
        if not actor.can_edit_resource(experiment):
            raise PermissionError('Permission denied')
