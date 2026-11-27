"""Unit tests for forum core logic."""
import pytest

import forum as core


@pytest.fixture
def empty_store(tmp_path, monkeypatch):
    monkeypatch.setattr(core, "DATA_FILE", str(tmp_path / "posts.json"))
    return tmp_path


def _sample(**overrides):
    data = {'title': 'Why is my test failing?', 'author': 'tester', 'category': 'Python', 'body': 'It passes locally but not in CI.', 'status': 'open'}
    data.update(overrides)
    return data


def test_add_and_list(empty_store):
    record = core.add_record(_sample())
    assert record["id"] == 1
    records = core.list_records()
    assert len(records) == 1
    assert records[0]["id"] == record["id"]


def test_add_requires_required_fields(empty_store):
    with pytest.raises(core.ForumError):
        core.add_record(_sample(title=""))


def test_search_finds_matching_text(empty_store):
    core.add_record(_sample())
    needle = str(_sample()["title"])[:4]
    assert len(core.list_records(search=needle)) == 1
    assert core.list_records(search="zzzz-no-match") == []


def test_update_and_delete(empty_store):
    record = core.add_record(_sample())
    updated = core.update_record(record["id"], {"title": "Updated question title"})
    assert updated["id"] == record["id"]
    assert core.delete_record(record["id"])["id"] == record["id"]
    assert core.list_records() == []
    with pytest.raises(core.ForumError):
        core.get_record(record["id"])


def test_stats_counts(empty_store):
    core.add_record(_sample())
    core.add_record(_sample())
    assert core.stats()["total"] == 2


def test_update_missing_record_raises(empty_store):
    with pytest.raises(core.ForumError):
        core.update_record(999, {"title": "Updated question title"})



def test_reply_and_solve(empty_store):
    post = core.add_record(_sample())
    core.add_reply(post["id"], "helper", "Try restarting the server.")
    assert len(core.get_record(post["id"])["replies"]) == 1
    core.upvote(post["id"])
    assert core.get_record(post["id"])["votes"] == 1
    core.mark_solved(post["id"])
    assert core.get_record(post["id"])["status"] == "solved"


def test_reply_to_missing_post_raises(empty_store):
    with pytest.raises(core.ForumError):
        core.add_reply(999, "helper", "Nope.")

