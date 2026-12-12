"""Gera graficos de validacao do Desafio 5 usando o gabarito apenas para avaliar."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'modelos'))
from desafio5_quatro import DecisorQuatro


def main():
    df = pd.read_csv(ROOT / 'dados' / 'quatro_robos.csv')
    saidas = []
    for _, ep in df.groupby('episodio', sort=True):
        decisor = DecisorQuatro()
        for r in ep.itertuples():
            robos = []
            for nome in ('r1', 'r2', 'r3', 'r4'):
                robos.append({k: getattr(r, f'{nome}_{k}') for k in
                    ('x', 'y', 'theta', 'bola_dist', 'bola_ang')})
            saidas.append(decisor.passo(r.t, robos))

    df['bx_est'] = [s[1] for s in saidas]
    df['by_est'] = [s[2] for s in saidas]
    fig, axes = plt.subplots(df.episodio.nunique(), 1, figsize=(12, 8), squeeze=False)
    for ax, (n, ep) in zip(axes[:, 0], df.groupby('episodio', sort=True)):
        ax.plot(ep.t, ep.bola_x_real, label='X real')
        ax.plot(ep.t, ep.bx_est, '--', label='X estimada')
        ax.plot(ep.t, ep.bola_y_real, label='Y real')
        ax.plot(ep.t, ep.by_est, '--', label='Y estimada')
        ax.set_title(f'Episodio {n} — trajetória real e estimada')
        ax.set_ylabel('Posição (m)')
        ax.grid(True, alpha=.25)
        ax.legend(ncol=4)
    axes[-1, 0].set_xlabel('Tempo (s)')
    fig.suptitle('Desafio 5 — fusão das leituras dos quatro robôs')
    fig.tight_layout()
    fig.savefig(ROOT / 'graficos' / 'bola_real_vs_estimada.png', dpi=170)
    plt.close(fig)

    erros = []
    for i in range(1, 5):
        d, a = df[f'r{i}_bola_dist'], df[f'r{i}_bola_ang']
        ang = df[f'r{i}_theta'] + a
        x = df[f'r{i}_x'] + d * np.cos(ang)
        y = df[f'r{i}_y'] + d * np.sin(ang)
        m = d.notna()
        erros.append(np.hypot(x[m] - df.loc[m, 'bola_x_real'],
                              y[m] - df.loc[m, 'bola_y_real']))
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.boxplot(erros, tick_labels=['R1', 'R2', 'R3', 'R4'], showfliers=False)
    ax.set_title('Erro das leituras individuais por robô')
    ax.set_ylabel('Erro de posição (m)')
    ax.grid(axis='y', alpha=.25)
    fig.tight_layout()
    fig.savefig(ROOT / 'graficos' / 'erro_por_robo.png', dpi=170)
    plt.close(fig)
    print('Graficos gerados na pasta graficos/.')


if __name__ == '__main__':
    main()
