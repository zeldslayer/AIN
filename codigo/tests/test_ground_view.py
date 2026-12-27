import unittest
from ain.ground import Ground, Strip
from ain.ground_view import scene

class GroundSceneTests(unittest.TestCase):
    def test_exact_bounds_and_semantic_marks(self):
        ground = Ground('1.5', (Strip('a','Acera','2'), Strip('m','Marca','0',marking=True), Strip('b','Calzada','6')))
        items = scene(ground)
        self.assertEqual([(i.id,i.left,i.right,i.kind) for i in items], [('a','-4','-2','surface'),('m','-2','-2','marking'),('b','-2','4','surface')])
        self.assertTrue(all(i.y is None for i in items))

    def test_coincident_selection_cycles_without_losing_surface(self):
        from ain.ground_view import pick_component
        positions = [('a', 10, 30), ('m', 30, 30), ('c', 30, 30), ('b', 30, 60)]
        selected = None
        for expected in ('m', 'c', 'a', 'b', 'm'):
            selected = pick_component(positions, 30, selected)
            self.assertEqual(selected, expected)
        self.assertEqual(pick_component(positions, 45, 'm'), 'b')
        self.assertIsNone(pick_component(positions, 80, 'b'))

    def test_projection_extreme_exact_coordinates(self):
        from ain.ground_view import project_positions
        for magnitude in ('1' + '0'*400, '0.' + '0'*400 + '1'):
            bounds = {'a': ('-'+magnitude, '0'), 'b': ('0', magnitude)}
            self.assertEqual(project_positions(bounds, 124), [('a',12.0,62.0),('b',62.0,112.0)])
        self.assertEqual(project_positions({}, 124), [])
