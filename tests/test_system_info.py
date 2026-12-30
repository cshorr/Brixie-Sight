from brixie_sight.system_info import get_system_info


def test_get_system_info():
    info = get_system_info()

    assert isinstance(info, dict)
    assert info["hostname"]
    assert info["operating_system"]
    assert info["os_release"]
    assert info["architecture"]
    assert info["python_version"]