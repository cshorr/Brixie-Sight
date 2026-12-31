from brixie_sight.devices import DEVICES


def test_device_registry():
    assert len(DEVICES) == 8


def test_every_device_has_required_fields():
    required = {"id", "name", "type", "os", "owner", "monitoring_profile"}

    for device in DEVICES:
        assert required.issubset(device.keys())


def test_device_ids_are_unique():
    ids = [device["id"] for device in DEVICES]
    assert len(ids) == len(set(ids))


def test_debby_devices_default_to_presence():
    debby_devices = [
        d for d in DEVICES if d["owner"] == "Debby"
    ]

    assert all(
        d["monitoring_profile"] == "presence"
        for d in debby_devices
    )