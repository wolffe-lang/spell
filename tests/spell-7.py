def invalid(cli, root, operand):
    d = root / "dict"
    d.write_text("cat\n")
    p = cli("--dict", d, *operand, data=b"cat\n\xff\nunchecked\n")
    assert p.returncode == 2 and not p.stdout, p
    assert b"stdin:2: not UTF-8" in p.stderr, p


def explicit(cli, root, _env, _binary):
    invalid(cli, root, ("-",))


def implicit(cli, root, _env, _binary):
    invalid(cli, root, ())


def eof(cli, root, _env, _binary):
    d = root / "dict"
    d.write_text("cat\n")
    for args in ((), ("-",)):
        for data in (b"cat\n", b"cat", b""):
            p = cli("--dict", d, *args, data=data)
            assert p.returncode == 0 and not p.stdout and not p.stderr, p


CASES = {"stdin-invalid-explicit": explicit, "stdin-invalid-implicit": implicit, "stdin-eof": eof}
