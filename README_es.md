<div align="center">
  <img src="assets/banner.png" alt="Logo de AlphaFish" width="600"/>
  <br><br>

  [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
  [![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
  [![Status](https://img.shields.io/badge/Status-Alpha-orange.svg)]()
  [![LinkedIn](https://img.shields.io/badge/Author-Luis%20Yoplac%20Cortez-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/luis-yoplac-cortez-10397328b)
  
  <br><br>

  **AlphaFish** es una infraestructura de código abierto para **investigación financiera cuantitativa y trading algorítmico**.
</div>

<br>

Inspirado en la idea de un ecosistema abierto como los frameworks de agentes, AlphaFish aspira a convertirse en una **plataforma modular y extensible donde investigadores, desarrolladores y traders puedan construir, probar y desplegar estrategias cuantitativas a través de múltiples brokers.**

En lugar de herramientas aisladas, AlphaFish proporciona un **ecosistema unificado de inteligencia financiera**.

Explora los mercados. Descubre alfa. Nada con los peces.

[English](README.md) | [Português](README_pt.md) | [中文](README_zh.md)

---

## 🌊 Visión

Actualmente, la investigación financiera está fragmentada.

Las fuentes de datos, los brokers, los motores de backtesting y los modelos están desconectados. Los investigadores unen todo con scripts frágiles.

AlphaFish pretende resolver esto creando una **infraestructura abierta unificada para finanzas cuantitativas**.

El ecosistema soportará:

* trading multi-broker
* investigación cuantitativa
* análisis de opciones
* estrategias algorítmicas
* agentes de IA para investigación financiera
* backtesting y paper trading

Todo dentro de una **arquitectura interoperable única**.

---

## 🐠 La Metáfora del Océano

AlphaFish utiliza un ecosistema oceánico para representar su arquitectura.

| Símbolo | Significado |
| --- | --- |
| 🐠 AlphaFish | Motor principal de investigación |
| 🐠 Peces Pequeños | Traders algorítmicos minoristas |
| 🦈 Tiburones | Modelos cuantitativos avanzados |
| 🐙 Pulpos | Sistemas multi-agente |
| 🐠🐠🐠 Cardúmenes | Pipelines de datos y scrapers |
| 🐡 Peces Elegantes | Análisis de mercado e interpretabilidad |

Este lenguaje visual ayuda a estructurar el ecosistema y hace que el proyecto sea más fácil de explorar.

---

## ⚙️ Principios Fundamentales

AlphaFish sigue unos pocos principios fundamentales:

**1. Agnóstico al Broker**

Las estrategias deben funcionar en múltiples brokers.

```text
IBKR
Alpaca
Binance
Tradier
```

La plataforma abstrae las APIs de los brokers en una interfaz unificada.

---

**2. Primero la Investigación**

La plataforma prioriza **los flujos de trabajo de investigación cuantitativa**:

* ingesta de datos
* ingeniería de características (feature engineering)
* experimentación con modelos
* backtesting

---

**3. Arquitectura Modular**

AlphaFish está construido como un **ecosistema de plugins**.

Los módulos se pueden añadir de forma independiente.

```text
alphafish-core
alphafish-broker-ibkr
alphafish-data
alphafish-strategies
alphafish-agents
```

---

**4. Diseñado para Código Abierto**

El objetivo es crear una infraestructura abierta donde la comunidad pueda contribuir:

* estrategias de trading
* integraciones de brokers
* conjuntos de datos
* modelos

---

## 🚀 Ejemplo (Visión Futura)

```python
from alphafish import Broker, StrategyEngine

broker = Broker.connect("ibkr")

engine = StrategyEngine(broker)

engine.run("momentum_strategy", asset="SPY")
```

Cambiando de broker:

```python
broker = Broker.connect("alpaca")
```

Misma estrategia. Mismo código.

---

## 🧠 Ecosistema Planeado

```text
AlphaFish
│
├── alphafish-core
│
├── alphafish-brokers
│   ├── ibkr
│   ├── alpaca
│   └── binance
│
├── alphafish-data
│
├── alphafish-strategies
│
├── alphafish-models
│
├── alphafish-agents
│
└── alphafish-backtest
```

---

## 🐠 ¿Por qué "AlphaFish"?

En los mercados financieros, todo el mundo busca **alfa** (alpha).

AlphaFish representa la idea de que **incluso un pez pequeño puede explorar el océano financiero y descubrir alfa** utilizando herramientas abiertas.

De **peces pequeños a tiburones del mercado**.

---

## 📍 Hoja de Ruta

### Fase 1 — Cimientos

* Capa de abstracción de brokers
* Integración con IBKR
* Motor de investigación de opciones

### Fase 2 — Plataforma de Investigación

* motor de backtesting
* feature store (almacén de características)
* framework de estrategias

### Fase 3 — Sistemas Inteligentes

* agentes de IA financieros
* descubrimiento de estrategias
* automatización de investigación

---

## 🤝 Contribuciones

AlphaFish está diseñado para crecer como un ecosistema abierto.

Se aceptan contribuciones en:

* integraciones de brokers
* modelos cuantitativos
* estrategias de trading
* herramientas de investigación

---

## 📜 Licencia

Licencia MIT

---

🐟 **AlphaFish — Explora el océano financiero.**
