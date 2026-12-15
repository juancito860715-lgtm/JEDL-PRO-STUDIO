# H-SC — Reconciliación específica de las cinco excepciones A.1

**Versión:** 0.1.0  
**Fecha:** 2026-12-15  
**Estado:** auditoría de estado completada; cinco excepciones continúan controladas y excluidas de la modelización.

## 1. Propósito

Corregir y precisar el estado de las cinco excepciones enumeradas en `HSC_A1_ADJUDICATION_REGISTER_v1.2.1.md`, sin cerrar casos por inferencia, sin elevar relaciones automáticas de `curation.json` a evidencia verificada y sin alterar `source.json` ni `curation.json`.

## 2. Reconciliación individual

| ID | Expresión | Evidencia localizada | Pendiente exacto | Estado |
|---|---|---|---|---|
| 69-05 | polvorín | La excepción continúa individualizada en el registro A.1. | El contraste documental específico no está acreditado en el expediente. | EXCEPCIÓN ABIERTA; excluida |
| 72-05 | cetro | El bloque 71–80 conserva una glosa léxica: insignia de autoridad o dignidad, con uso histórico/simbólico. | Falta documentar el synset/sentido y las relaciones de la fuente WordNet solicitada; la glosa del bloque no sustituye ese contraste. | EXCEPCIÓN ABIERTA; excluida |
| 77-01 | Banderas | La excepción y la forma plural original se mantienen identificadas. | Falta el contraste WordNet verificable para el sentido pertinente; no se acepta una sugerencia automática sin synset y evidencia. | EXCEPCIÓN ABIERTA; excluida |
| 94-03 | leontina | El bloque 91–99 conserva una glosa léxica histórica de cadena ornamental asociada tradicionalmente a reloj de bolsillo u otros accesorios. | Falta documentar el synset/sentido y las relaciones de la fuente WordNet solicitada. | EXCEPCIÓN ABIERTA; excluida |
| 96-01 | desafío | El bloque 91–99 contiene la glosa: «reto, enfrentamiento verbal o situación que exige respuesta; sentidos contextuales». | La glosa léxica existe; lo que falta es la explicación/correspondencia concreta de «desafío» dentro de la charada común. | EXCEPCIÓN ABIERTA; excluida |

## 3. Corrección de la descripción anterior de 96-01

La versión v1.2.1 del registro A.1 describe 96-01 como si faltara toda explicación específica del sentido. Esa formulación debe corregirse: el bloque `HSC_A1_BLOCK_91_99.md` ya registra una glosa léxica explícita. La carencia pendiente no es una definición general, sino la correspondencia de charada común y el contexto que la fundamenta.

Esta precisión no cambia el estado de exclusión. El sentido lingüístico y la correspondencia charadera son criterios distintos; completar uno no completa automáticamente el otro.

## 4. Criterio para los contrastes WordNet

La documentación institucional del Spanish WordNet MCR 3.0 indica que está enlazado a Princeton WordNet 3.0 y que su distribución utiliza licencia CC BY 3.0. El recurso puede servir como contraste léxico, pero la descripción general del recurso no constituye evidencia individual para un lema.

Para cerrar una excepción WordNet debe quedar documentado, como mínimo:
- nombre y versión exacta del recurso;
- lema consultado, respetando forma y número;
- synset o identificador de sentido;
- glosa pertinente;
- relación léxica y dirección, si se utiliza;
- explicación de por qué ese sentido corresponde o no a la expresión investigada;
- separación explícita entre sentido lingüístico y correspondencia de charada común.

Los registros automáticos de `curation.json` no satisfacen por sí solos estos requisitos. No se declaran verificados.

## 5. Estado reconciliado

- 438 registros elegibles mantienen su estado operativo A.1.
- 5 excepciones permanecen explícitas, aisladas y excluidas.
- 96-01 tiene glosa léxica documentada; su correspondencia charadera sigue pendiente.
- No se modifica el total de 438/5.
- Ninguna de las cinco se incorpora a generación de variables, parámetros o trayectorias.
- La presente nota corrige la descripción de 96-01 sin sobrescribir las versiones anteriores del registro.

**Dictamen:** no es posible declarar las cinco excepciones cerradas con la evidencia actualmente archivada. Hacerlo produciría un cierre nominal, no documental.
