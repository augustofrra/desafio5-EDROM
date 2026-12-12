"""Testes basicos de contrato para o DecisorQuatro."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'modelos'))
from desafio5_quatro import DecisorQuatro


class TestDesafio5(unittest.TestCase):
    def test_saida_tem_quatro_papeis_e_um_atacante(self):
        decisor = DecisorQuatro()
        robos = [
            {'x': -1.0, 'y': 0.0, 'theta': 0.0, 'bola_dist': 1.0, 'bola_ang': 0.0},
            {'x': -2.0, 'y': 0.0, 'theta': 0.0, 'bola_dist': 2.0, 'bola_ang': 0.0},
            {'x': -3.0, 'y': 0.0, 'theta': 0.0, 'bola_dist': 3.0, 'bola_ang': 0.0},
            {'x': -4.0, 'y': 0.0, 'theta': 0.0, 'bola_dist': 4.0, 'bola_ang': 0.0},
        ]
        papeis, bx, by = decisor.passo(0.0, robos)
        self.assertEqual(len(papeis), 4)
        self.assertEqual(papeis.count('atacante'), 1)
        self.assertEqual(papeis.count('defensor'), 3)
        self.assertIsNotNone(bx)
        self.assertIsNotNone(by)


if __name__ == '__main__':
    unittest.main()
