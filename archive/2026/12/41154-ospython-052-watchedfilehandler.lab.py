import tempfile, pathlib, logging, logging.handlers

with tempfile.TemporaryDirectory() as d:
    p = pathlib.Path(d) / 'app.log'
    old = p.with_suffix('.log.1')
    h = logging.handlers.WatchedFileHandler(p, encoding='utf-8')
    l = logging.getLogger('rotation_lab')
    l.handlers = [h]
    l.propagate = False
    l.setLevel(logging.INFO)
    try:
        l.info('before')
        inode = p.stat().st_ino
        p.rename(old)
        p.touch()
        assert p.stat().st_ino != inode
        l.info('after')
        assert old.read_text() == 'before\n'
        assert p.read_text() == 'after\n'
        print('3 assertions passed')
    finally:
        h.close()
        l.removeHandler(h)
