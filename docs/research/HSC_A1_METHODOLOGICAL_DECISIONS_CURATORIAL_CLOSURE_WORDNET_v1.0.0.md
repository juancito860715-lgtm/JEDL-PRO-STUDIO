# H-SC A.1 — Decisiones metodológicas: cierre de curaduría autoral y separación de WordNet v1.0.0

**Fecha:** 2026-12-14  
**Estado:** decisiones adoptadas; aplicación documental registrada.  
**Ámbito:** fase A.1, corpus 00–99 y sus 443 registros.  
**Carácter:** documento metodológico complementario. No reemplaza la fuente, la curaduría JSON ni los bloques originales.

## 1. Decisión 1 — Preservación y cierre de la curaduría autoral

Se declara **completada la recepción de la curaduría autoral aportada por el investigador** para las expresiones que estaban pendientes de descripción en el intercambio de trabajo del 14 de diciembre de 2026.

Reglas obligatorias:

1. Las definiciones, sentidos, ejemplos y asociaciones aportados por el investigador se preservan como **curaduría autoral del investigador**.
2. Ninguna fuente externa puede sustituirlos, corregirlos automáticamente ni convertir su ausencia en una presunción de falsedad.
3. Se conserva la expresión exacta, sus modificadores, su forma singular/plural y sus sentidos diferenciados.
4. Se distinguen definiciones literales, proximidades léxicas, asociaciones culturales o religiosas, asociaciones contextuales y asociaciones narrativas.
5. Una asociación no se convierte automáticamente en sinonimia, taxonomía, causalidad ni relación semántica confirmada.
6. Las expresiones coordinadas se mantienen como conceptos separados cuando así fueron indicadas.
7. Las notas externas, cuando sean pertinentes, se añaden como contraste independiente y nunca como reemplazo de la voz del investigador.

El cierre aquí declarado corresponde a la **recepción y preservación de las explicaciones autorales**. No declara demostradas todas las relaciones propuestas ni cierra por sí solo la adjudicación analítica global de A.1.

### 1.1 Precisión sobre los estados del registro maestro

El estado `PENDIENTE` utilizado en `HSC_A1_ADJUDICATION_REGISTER_v1.0.0.md` no debe interpretarse como «el investigador no proporcionó una explicación» ni como «la curaduría está incompleta». En ese registro, `PENDIENTE` se refiere a que todavía falta documentar una **decisión analítica individual** sobre sentidos, capas, tipos de relación, fundamento y alcance.

Por tanto, deben mantenerse separados estos dos ejes:

- **Estado de curaduría autoral:** recepción de las explicaciones del investigador completada para el conjunto señalado.
- **Estado de adjudicación A.1:** permanece abierto mientras no se hayan examinado y documentado individualmente las relaciones y condiciones de cierre establecidas en el registro maestro.

No se debe convertir el cierre del primer eje en un cierre automático del segundo.

## 2. Decisión 2 — WordNet como contraste léxico independiente

WordNet se utilizará únicamente como **recurso auxiliar de contraste léxico**, no como autoridad sobre el significado popular-cultural de la charada.

Para cada término solicitado, la ficha de contraste deberá registrar, cuando exista y pueda verificarse:

- recurso y edición consultados;
- idioma y versión;
- lema exacto y forma consultada;
- sentido/synset pertinente, con identificador verificable;
- glosa y relaciones léxicas pertinentes;
- correspondencia o falta de correspondencia con el sentido investigado;
- límites del contraste y fecha de consulta.

Reglas de interpretación:

1. Una coincidencia de lema no demuestra que se trate del mismo sentido.
2. Una relación en WordNet no confirma por sí sola una relación propia de la charada.
3. La ausencia de una entrada o sentido en WordNet no invalida la curaduría autoral.
4. Una definición tomada de un diccionario general no se presentará como resultado de WordNet.
5. No se afirmará que WordNet fue consultado si no existe evidencia verificable de la consulta y del resultado.
6. Si no puede verificarse una edición, synset o glosa, el resultado se marcará como **NO VERIFICADO**, no se completará por inferencia.

### 2.1 Términos señalados para contraste

Se mantienen como tareas documentales independientes, entre otros términos expresamente solicitados:

- 69 — **polvorín**
- 72 — **cetro**
- 77 — **banderas**
- 94 — **leontina**
- 96 — **pícaro**

Este listado identifica solicitudes de contraste; no afirma que las consultas hayan sido completadas ni anticipa sus resultados. Cualquier término adicional solicitado expresamente se añadirá al registro de consultas sin alterar la curaduría autoral.

## 3. Decisión 3 — Corrección textual y límites de cierre

Se fija la siguiente transcripción de la curaduría del investigador:

- **83 — El bastón:** «soporte u objeto que se utiliza para ayudar a caminar o para guiar».

Esta formulación sustituye la lectura errónea introducida en una respuesta anterior («sudar»). No se atribuye al investigador un error que no cometió.

Se adoptan además estos límites:

- La curaduría autoral puede declararse recibida y cerrada como conjunto de descripciones.
- Las relaciones semánticas deben seguir siendo examinadas y justificadas por separado.
- A.1 no se declara globalmente cerrada hasta cumplir todas las condiciones verificables del registro maestro.
- Las fases B–E no se consideran iniciadas ni completadas por efecto de este documento.
- No se modifican `data/semantic-dictionary/source.json` ni `data/semantic-dictionary/curation.json`.
- Las futuras actualizaciones del registro maestro, bloques o notas deben ser versionadas y conservar trazabilidad.

## 4. Dictamen consolidado

A partir de esta decisión:

1. **Curaduría autoral:** cerrada en cuanto a la recepción de las explicaciones aportadas por el investigador en esta etapa.
2. **WordNet:** contraste pendiente de ejecución y documentación verificable para los términos solicitados.
3. **Adjudicación A.1:** abierta; el cierre de curaduría no equivale a validar todas las relaciones ni a cerrar la fase.

Este documento fija el criterio para las siguientes actualizaciones del expediente H-SC y evita que futuras revisiones confundan ausencia de evidencia externa con ausencia de curaduría autoral.
