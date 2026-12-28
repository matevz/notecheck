from unittest.mock import Mock, patch

from django.test import SimpleTestCase

from .models import DiatonicPitch, IntervalSubmission
from .views import get_questions_answers


class IntervalRenderingTests(SimpleTestCase):
    @patch('notecheck.views.generate_svg')
    def test_natural_cancels_altered_unison(self, generate_svg):
        submission = Mock(spec=IntervalSubmission)
        submission.answers = ['']
        submission.get_score_vector.return_value = [False]
        submission.get_clef.return_value = 'Treble'
        wrapper = Mock()
        wrapper.get_instance.return_value = submission

        for first, second, expected in [
            ((29, -1), (29, 0), "d'!1"),
            ((29, 1), (29, 0), "d'!1"),
            ((29, 0), (29, 0), "d'1"),
            ((29, -1), (30, 0), "e'1"),
            ((29, -1), (36, 0), "d''1"),
            ((29, 0), (29, 1), "dis'1"),
        ]:
            with self.subTest(first=first, second=second):
                submission.get_pitch_pairs.return_value = [
                    (DiatonicPitch(*first), DiatonicPitch(*second))
                ]
                get_questions_answers(wrapper, 'en')
                self.assertIn('BarLine ' + expected + ' }', generate_svg.call_args[0][0])
