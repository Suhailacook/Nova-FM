from app.status import _sources_from_payload


def test_sources_accept_single_object():
    assert _sources_from_payload({"icestats": {"source": {"mount": "/nova-fm.mp3"}}}) == [
        {"mount": "/nova-fm.mp3"}
    ]


def test_sources_accept_list():
    sources = [{"mount": "/one.mp3"}, {"mount": "/two.mp3"}]
    assert _sources_from_payload({"icestats": {"source": sources}}) == sources


def test_sources_handle_missing_or_unexpected_data():
    assert _sources_from_payload({}) == []
    assert _sources_from_payload({"icestats": {"source": None}}) == []
