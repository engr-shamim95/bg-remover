## Resolved: Python 3.13 `except` variable scoping bug

The lambda in `desktop.py:231` captured `e` from the `except` clause. Python 3.13 (PEP 709) clears `except` variables after the block ends, so the deferred lambda couldn't access it.

**Fix:** Captured `str(e)` into a local `err_msg` variable before the lambda:

```python
except Exception as e:
    err_msg = str(e)
    self.root.after(0, lambda: self.on_error(err_msg))
```
