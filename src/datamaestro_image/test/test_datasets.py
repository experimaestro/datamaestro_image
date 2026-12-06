# --- Task and types definitions

import unittest

from datamaestro.test import DatasetTests


class MainTest(DatasetTests, unittest.TestCase):
    def test_ids(self):
        """Dataset ids should not change"""
        assert {dataset.id for dataset in self.repository} == {
            "com.lecun.mnist",
            "hk.edu.cuhk.ie.mmlab.celeba",
        }


if __name__ == "__main__":
    unittest.main()
