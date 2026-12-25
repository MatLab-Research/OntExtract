"""Coverage for deletion of experiments that contain documents."""

import pytest

from app.dto.experiment_dto import CreateExperimentDTO
from app.models.app_settings import AppSetting
from app.models.document import Document
from app.models.experiment import Experiment
from app.models.experiment_document import ExperimentDocument
from app.models.prov_o_models import ProvActivity, ProvEntity
from app.services.experiment_lifecycle_service import ExperimentLifecycleService
from app.services.experiment_service import get_experiment_service


@pytest.fixture
def experiment_id(db_session, test_user, sample_document):
    return get_experiment_service().create_experiment(
        CreateExperimentDTO(
            name='Experiment with a document',
            description='',
            experiment_type='temporal_evolution',
            document_uuids=[str(sample_document.uuid)],
            configuration={},
        ),
        test_user.id,
    ).id


def _version_id(experiment_id):
    return ExperimentDocument.query.filter_by(
        experiment_id=experiment_id
    ).one().document_id


def test_delete_purges_provenance_and_versions(
    experiment_id, test_user, sample_document, db_session
):
    version_id = _version_id(experiment_id)
    assert ProvActivity.query.filter(
        ProvActivity.activity_parameters['experiment_id'].astext == str(experiment_id)
    ).count()

    get_experiment_service().delete_experiment(experiment_id, test_user.id)

    db_session.expire_all()
    assert db_session.get(Experiment, experiment_id) is None
    assert db_session.get(Document, version_id) is None
    assert db_session.get(Document, sample_document.id) is not None
    assert not ProvActivity.query.filter(
        ProvActivity.activity_parameters['experiment_id'].astext == str(experiment_id)
    ).count()


def test_delete_can_keep_provenance(
    experiment_id, test_user, db_session, monkeypatch
):
    monkeypatch.setattr(
        AppSetting, 'get_setting', lambda *args, **kwargs: False
    )
    entity_count = ProvEntity.query.count()

    get_experiment_service().delete_experiment(experiment_id, test_user.id)

    assert db_session.get(Experiment, experiment_id) is None
    assert ProvEntity.query.count() == entity_count


def test_delete_keeps_version_used_by_duplicate(
    experiment_id, test_user, db_session
):
    version_id = _version_id(experiment_id)
    duplicate_id = ExperimentLifecycleService.duplicate(
        experiment_id, test_user.id
    ).id

    get_experiment_service().delete_experiment(experiment_id, test_user.id)

    db_session.expire_all()
    assert db_session.get(Document, version_id) is not None
    assert _version_id(duplicate_id) == version_id

    get_experiment_service().delete_experiment(duplicate_id, test_user.id)
    db_session.expire_all()
    assert db_session.get(Document, version_id) is None
