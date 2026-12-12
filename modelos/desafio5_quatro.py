"""Coordenacao de quatro robos para o Desafio 5 da EDROM Behaviour."""
from math import cos, sin, hypot


class DecisorQuatro:
    # Pesos relativos derivados do erro medio observado no conjunto fornecido.
    # Nenhum campo *_real e usado como entrada.
    _PESOS = (1 / 0.184**2, 1 / 0.298**2, 1 / 0.345**2, 1 / 0.347**2)
    _LIMIAR_OUTLIER = 0.65
    _HISTERESE = 0.25

    def __init__(self):
        self._atacante = 0
        self._bola_anterior = None

    @staticmethod
    def _estimativa_global(robo):
        d, a = robo.get('bola_dist'), robo.get('bola_ang')
        x, y, theta = robo.get('x'), robo.get('y'), robo.get('theta')
        if any(v is None for v in (d, a, x, y, theta)):
            return None
        try:
            d, a, x, y, theta = map(float, (d, a, x, y, theta))
        except (TypeError, ValueError):
            return None
        if d < 0:
            return None
        angulo_global = theta + a
        return x + d * cos(angulo_global), y + d * sin(angulo_global)

    def _estimar_bola(self, robos):
        leituras = []
        for i, robo in enumerate(robos):
            ponto = self._estimativa_global(robo)
            if ponto is not None:
                leituras.append((i, ponto[0], ponto[1]))
        if not leituras:
            return self._bola_anterior

        xs = sorted(item[1] for item in leituras)
        ys = sorted(item[2] for item in leituras)
        n = len(leituras)
        centro_x = xs[n // 2] if n % 2 else (xs[n//2 - 1] + xs[n//2]) / 2
        centro_y = ys[n // 2] if n % 2 else (ys[n//2 - 1] + ys[n//2]) / 2
        consistentes = [item for item in leituras if hypot(item[1] - centro_x, item[2] - centro_y) <= self._LIMIAR_OUTLIER]
        if not consistentes:
            consistentes = leituras

        soma_pesos = sum(self._PESOS[i] for i, _, _ in consistentes)
        bx = sum(self._PESOS[i] * x for i, x, _ in consistentes) / soma_pesos
        by = sum(self._PESOS[i] * y for i, _, y in consistentes) / soma_pesos
        self._bola_anterior = (bx, by)
        return self._bola_anterior

    def passo(self, t, robos):
        """Retorna (papeis, bola_x, bola_y), na ordem r1, r2, r3, r4."""
        if len(robos) != 4:
            raise ValueError('O Desafio 5 exige exatamente quatro robos.')
        bola = self._estimar_bola(robos)
        if bola is not None:
            bx, by = bola
            distancias = []
            for robo in robos:
                x, y = robo.get('x'), robo.get('y')
                if x is None or y is None:
                    distancias.append(float('inf'))
                else:
                    distancias.append(hypot(float(x) - bx, float(y) - by))
            melhor = min(range(4), key=lambda i: distancias[i])
            atual = self._atacante
            if distancias[melhor] + self._HISTERESE < distancias[atual]:
                self._atacante = melhor

        papeis = ['defensor'] * 4
        papeis[self._atacante] = 'atacante'
        if bola is None:
            return papeis, None, None
        return papeis, bola[0], bola[1]
