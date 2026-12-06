import unittest

from clock.gua_w_clock import assess_witness, assessment_to_dict


class ClockEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.p13582 = {
            "witness_id": "elephantine:100280",
            "source_date": {
                "regnal_year": 35,
                "month": None,
                "month_text": "ı͗bd 4 pr.t",
                "day": None,
                "ruler_text": "pr-ꜥꜣ Tꜣrywš",
            },
            "transcription": {
                "exact_wording": "ḥsb.t 35 ı͗bd 4 pr.t n pr-ꜥꜣ Tꜣrywš",
                "language": "Early Demotic",
                "status": "published_transcription_not_image_collated",
            },
            "normalized_date": {
                "ruler": "Darius I",
                "month": "Pharmuthi",
                "day": None,
                "normalization_source": "Elephantine institutional catalogue",
            },
        }

    def test_p13582_precision_is_month_not_day(self):
        result = assess_witness(self.p13582)
        self.assertEqual(result.precision, "month")
        self.assertTrue(any(i.field == "source_date.day" and i.code == "INFO" for i in result.issues))

    def test_source_and_normalized_month_are_not_conflated(self):
        result = assess_witness(self.p13582)
        self.assertEqual(result.source_components["month_text"], "ı͗bd 4 pr.t")
        self.assertEqual(result.normalized_components["month"], "Pharmuthi")
        self.assertIsNone(result.source_components["day"])

    def test_assessment_never_claims_conversion(self):
        payload = assessment_to_dict(assess_witness(self.p13582))
        self.assertFalse(payload["conversion_performed"])
        self.assertEqual(payload["supported_precision"], "month")

    def test_invalid_day_is_rejected(self):
        record = {"witness_id": "x", "source_date": {"day": 0}}
        result = assess_witness(record)
        self.assertFalse(result.valid)
        self.assertTrue(any(i.code == "ERROR" and i.field == "source_date.day" for i in result.issues))

    def test_day_bearing_source_can_report_day_precision(self):
        record = {"witness_id": "test:day", "source_date": {"regnal_year": 30, "month": 8, "day": 15}}
        self.assertEqual(assess_witness(record).precision, "day")


if __name__ == "__main__":
    unittest.main()
