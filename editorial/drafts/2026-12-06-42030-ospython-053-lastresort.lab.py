import contextlib
import io
import logging

log = logging.getLogger('lesson.fallback')
log.setLevel(logging.DEBUG)
log.propagate = False

# Run as a standalone script in a fresh interpreter.
def capture(level):
    out = io.StringIO()
    with contextlib.redirect_stderr(out):
        log.log(level, 'event')
    return out.getvalue()

assert capture(logging.INFO) == ''
assert capture(logging.WARNING) == 'event\n'
assert capture(logging.ERROR) == 'event\n'
handler = logging.StreamHandler(io.StringIO())
handler.setLevel(logging.CRITICAL)
log.addHandler(handler)
assert capture(logging.WARNING) == ''
log.removeHandler(handler)
handler.close()
null = logging.NullHandler()
log.addHandler(null)
assert capture(logging.ERROR) == ''
log.removeHandler(null)
null.close()
assert capture(logging.ERROR) == 'event\n'
print('6/6 fallback checks passed')
