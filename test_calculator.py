import unittest

from calculator import calcular, somar, subtrair, multiplicar, dividir


class TestOperacoes(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(somar(2, 3), 5)

    def test_subtracao(self):
        self.assertEqual(subtrair(7, 4), 3)

    def test_multiplicacao(self):
        self.assertEqual(multiplicar(3, 4), 12)

    def test_divisao(self):
        self.assertEqual(dividir(10, 2), 5)

    def test_divisao_por_zero(self):
        with self.assertRaisesRegex(ValueError, "dividir por zero"):
            dividir(10, 0)

    def test_operador_invalido(self):
        with self.assertRaisesRegex(ValueError, "Operador inválido"):
            calcular(2, "%", 3)


if __name__ == "__main__":
    unittest.main()
