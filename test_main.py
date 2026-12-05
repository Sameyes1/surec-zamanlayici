import unittest

from algorithms.fifo import fifo
from algorithms.sjf import sjf
from algorithms.round_robin import round_robin


class TestSchedulerIntegration(unittest.TestCase):

    def setUp(self):
        self.processes = [
            {"pid": "P1", "arrival": 0, "burst": 5},
            {"pid": "P2", "arrival": 1, "burst": 3},
            {"pid": "P3", "arrival": 2, "burst": 1}
        ]

    def kontrol_et(self, sonuc, processes):
        results, gantt = sonuc

        self.assertEqual(len(results), len(processes))
        self.assertTrue(gantt)

        for result in results:
            self.assertIn("pid", result)
            self.assertIn("arrival", result)
            self.assertIn("burst", result)
            self.assertIn("start", result)
            self.assertIn("completion", result)
            self.assertIn("waiting", result)
            self.assertIn("turnaround", result)

            self.assertGreaterEqual(result["waiting"], 0)
            self.assertGreater(result["completion"], 0)

        toplam_calisma = sum(
            end - start
            for pid, start, end in gantt
            if pid != "IDLE"
        )

        self.assertEqual(
            toplam_calisma,
            sum(p["burst"] for p in processes)
        )

    def test_fifo(self):
        self.kontrol_et(fifo(self.processes), self.processes)

    def test_sjf(self):
        self.kontrol_et(sjf(self.processes), self.processes)

    def test_round_robin(self):
        self.kontrol_et(
            round_robin(self.processes, 2),
            self.processes
        )

    def test_gecersiz_quantum(self):
        with self.assertRaises(ValueError):
            round_robin(self.processes, 0)


if __name__ == "__main__":
    unittest.main()
