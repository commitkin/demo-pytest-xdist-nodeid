# Use fixed ZIP timestamps so the separate control can verify the same wheel.
import os
import setuptools

os.environ["SOURCE_DATE_EPOCH"] = "1788652800"
setuptools.setup()
