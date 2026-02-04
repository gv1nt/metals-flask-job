import os
import shutil
import unittest

from main import run_job


class TestJob(unittest.TestCase):

    def setUp(self):
        self.test_raw_dir = "test_raw"

    def tearDown(self):
        if os.path.exists(self.test_raw_dir):
            shutil.rmtree(self.test_raw_dir)

    def test_run_job_creates_file(self):
        path = run_job("2022-08-09", "gold", self.test_raw_dir)
        self.assertTrue(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()