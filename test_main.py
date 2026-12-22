from subnet import describe


def test_subnet():
    d = describe("192.168.10.77/26")
    assert (d["network"], d["broadcast"], d["hosts"]) == ("192.168.10.64", "192.168.10.127", 62)
    assert describe("10.0.0.1/31")["hosts"] == 2
