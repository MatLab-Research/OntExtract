"""Authorization coverage for the document processing routes."""

import pytest

from app.models.document import Document
from app.models.experiment import Experiment
from app.models.processing_job import ProcessingJob
from app.models.user import User
from app.services.base_service import NotFoundError
from app.services.document_access_service import DocumentAccessService


@pytest.fixture
def private_document(db_session):
    owner = User(
        username='document_owner',
        email='document_owner@example.com',
        password='testpass123',
        account_status='active',
    )
    db_session.add(owner)
    db_session.commit()
    document = Document(
        title='Private document',
        content='The original text of the document.',
        content_type='text',
        document_type='document',
        status='completed',
        user_id=owner.id,
    )
    db_session.add(document)
    db_session.commit()
    return document


@pytest.mark.parametrize(('action', 'payload'), [
    ('clean-text', {}),
    ('save-cleaned-text', {'cleaned_content': 'Replaced'}),
    ('entities', {}),
    ('metadata', {}),
    ('enhanced', {}),
])
def test_other_user_cannot_process_document(
    auth_client, private_document, action, payload
):
    response = auth_client.post(
        f'/process/document/{private_document.uuid}/{action}', json=payload
    )

    assert response.status_code == 403
    assert response.get_json()['error'] == 'Permission denied'
    assert Document.query.count() == 1
    assert ProcessingJob.query.count() == 0


def test_batch_rejects_documents_owned_by_another_user(
    auth_client, sample_document, private_document
):
    response = auth_client.post('/process/batch/enhanced', json={
        'document_ids': [sample_document.id, private_document.id],
    })

    assert response.status_code == 403
    assert ProcessingJob.query.count() == 0


def test_entities_rejects_experiment_owned_by_another_user(
    db_session, auth_client, sample_document, private_document
):
    experiment = Experiment(
        name='Private experiment',
        experiment_type='entity_extraction',
        user_id=private_document.user_id,
    )
    db_session.add(experiment)
    db_session.commit()

    response = auth_client.post(
        f'/process/document/{sample_document.uuid}/entities',
        json={'experiment_id': experiment.id},
    )

    assert response.status_code == 403


def test_owner_and_admin_can_edit_document(
    admin_user, test_user, sample_document
):
    DocumentAccessService.require_edit(sample_document, test_user)
    DocumentAccessService.require_edit(sample_document, admin_user)


def test_unknown_experiment_is_not_found(test_user, sample_document):
    with pytest.raises(NotFoundError):
        DocumentAccessService.require_edit(sample_document, test_user, 999999)
