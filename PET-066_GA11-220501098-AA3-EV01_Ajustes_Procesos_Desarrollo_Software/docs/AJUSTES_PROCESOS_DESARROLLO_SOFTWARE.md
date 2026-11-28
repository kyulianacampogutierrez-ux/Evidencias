# SERVICIO NACIONAL DE APRENDIZAJE — SENA

## Regional Cauca · Centro de Teleinformática y Producción Industrial (CTPI)

### Tecnólogo en Análisis y Desarrollo de Software (ADSO) · Ficha 3186681

---

# AJUSTES EN LOS PROCESOS DE DESARROLLO DE SOFTWARE

## Reingeniería del ciclo de vida a partir de los resultados de la verificación

| Campo | Detalle |
| :--- | :--- |
| **Evidencia** | GA11-220501098-AA3-EV01 |
| **Competencia** | 220501098 — Controlar la calidad del servicio de software de acuerdo con los estándares técnicos |
| **Actividad de aprendizaje** | GA11-220501098-AA3 — Ajustar procesos del desarrollo de software, según los resultados de la verificación |
| **Fase del proyecto** | Fase 5 — Evaluación (AP9 / AP11) |
| **Instrumento de evaluación** | IE-GA11-220501098-AA3-EV01 — Lista de chequeo de desempeño |
| **Aprendiz** | Karen Yuliana Campo |
| **Proyecto formativo** | Sistema de Gestión Gastronómica y Comercio Electrónico «Pizzería Gourmet Bella Italia Popayán» |
| **Lugar y fecha** | Popayán, Cauca — Noviembre de 2026 |

*Documento de reingeniería del proceso de desarrollo: reconoce la metodología adoptada, diagnostica el comportamiento del ciclo de vida, propone y documenta los cambios en la secuencia de ejecución y aplica los ajustes de nivel operativo y técnico con las buenas prácticas seleccionadas de los marcos de referencia.*

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

Un proceso de desarrollo de software no se corrige por intuición: se corrige con evidencia. Las bitácoras técnicas (**GA11-220501098-AA1-EV04**), los instrumentos de evaluación aplicados (**GA11-220501098-AA1-EV02** y **EV03**), los resultados del comportamiento del software (**GA11-220501098-AA2-EV01**) y el informe de experiencias aprendidas (**GA11-220501098-AA2-EV02**) dejaron un diagnóstico incómodo pero necesario: el producto final de la **Pizzería Gourmet Bella Italia Popayán** alcanzó la calidad requerida, pero el **proceso** que lo produjo fue ineficiente. Seis incidentes críticos (**INC‑01** a **INC‑06**), ocho decisiones de arquitectura (**ADR‑01** a **ADR‑08**) y un esfuerzo de retrabajo del **45%** en el módulo de comandas son la prueba de que el ciclo de vida necesitaba un rediseño y no solo parches.

La competencia **220501098: Controlar la calidad del servicio de software de acuerdo con los estándares técnicos** establece en su actividad de aprendizaje **GA11-220501098-AA3-EV01** la obligación de **evaluar el comportamiento llevado a cabo para realizar los ajustes en el proceso de desarrollo**, de acuerdo con la metodología seleccionada. Esto implica cinco compromisos concretos: reconocer la metodología, proponer cambios en la secuencia de ejecución de los procesos, documentarlos, aplicarlos en los niveles operativo y técnico, y seleccionar las buenas prácticas de calidad del marco de trabajo adoptado.

El presente documento resuelve esos cinco compromisos sobre un caso real. No se trata de un ejercicio teórico de manual: cada cambio registrado en el **control de cambios del proceso** responde a un hallazgo trazable de la verificación, cada ajuste operativo responde a una causa raíz documentada en las bitácoras y cada ajuste técnico fue implementado y medido. El resultado es un proceso de desarrollo versionado de la **v1.0 (lineal, reactivo, con pruebas al final)** a la **v2.0 (iterativo, preventivo, con pruebas desplazadas a la izquierda y puertas de calidad automatizadas)**.

La relevancia formativa del ejercicio es directa: en la industria, la diferencia entre un equipo que entrega software de calidad una vez y un equipo que lo entrega de forma sostenible no está en el talento individual, sino en la **madurez del proceso**. Este documento es la evidencia de que la aprendiz **Karen Yuliana Campo** no solo ejecutó un proyecto, sino que fue capaz de **auditar su propio proceso, rediseñarlo y demostrar la mejora con métricas**.

---

## 2. OBJETIVO Y ALCANCE DEL AJUSTE

### 2.1. Objetivo general

Ajustar el proceso de desarrollo de software del proyecto formativo mediante la redefinición documentada de su secuencia de ejecución, la aplicación de cambios operativos y técnicos y la incorporación de buenas prácticas de calidad seleccionadas de los marcos de referencia, con el fin de eliminar las causas raíz de los defectos detectados durante la verificación.

### 2.2. Objetivos específicos

1. Reconocer y caracterizar la metodología de desarrollo seleccionada y su grado de implementación real frente al grado declarado.
2. Diagnosticar el comportamiento del proceso mediante el análisis de los 12 registros de bitácora, 6 incidentes y 8 decisiones de arquitectura documentadas.
3. Proponer una nueva secuencia de ejecución de los procesos de desarrollo que desplace la detección de defectos hacia las fases tempranas.
4. Documentar formalmente cada cambio mediante solicitudes de cambio, decisiones de proceso (PADR) y control de versiones del proceso.
5. Aplicar los cambios de nivel operativo (roles, ceremonias, políticas de flujo, criterios de aceptación) y de nivel técnico (automatización, estandarización, infraestructura, trazabilidad).
6. Seleccionar y justificar las buenas prácticas de calidad adoptadas con base en su marco de referencia de origen.

### 2.3. Alcance y exclusiones

| Dimensión | Incluido en el ajuste | Excluido del alcance |
| :--- | :--- | :--- |
| **Ciclo de vida** | Fases de requisitos, diseño, construcción, verificación y despliegue | Operación y soporte post-entrega (Guía 10) |
| **Metodología** | Marco híbrido Scrum + XP + PSP / ISO/IEC 29110 | Adopción de SAFe, Lean Portfolio o escalamiento multi-equipo |
| **Artefactos** | Bitácoras, ADR, casos de prueba, checklists, pipeline | Documentación comercial y contractual |
| **Equipo** | 4 roles del proyecto formativo | Estructura organizacional del cliente |
| **Herramientas** | Git, GitHub, Node.js, PostgreSQL, Docker, Chrome DevTools | Licenciamiento de herramientas empresariales de pago |

---

## 3. RECONOCIMIENTO DE LA METODOLOGÍA SELECCIONADA

### 3.1. Marco metodológico adoptado y su justificación

El proyecto formativo no se desarrolló bajo una metodología pura, sino bajo un **modelo híbrido deliberado**: la agilidad de Scrum para gestionar el flujo de valor, la disciplina de ingeniería de XP para garantizar la calidad del código y el rigor documental de PSP e ISO/IEC 29110 para hacer el proceso auditable. Esta combinación es coherente con la naturaleza del proyecto: un equipo unipersonal con un cliente real (Don Giuseppe Rossi) y un producto de misión crítica para la operación diaria del negocio.

| Marco de referencia | Aporte al proceso | Grado de adopción declarado (v1.0) | Grado de adopción real verificado |
| :--- | :--- | :--- | :--- |
| **Scrum** | Iteraciones, tablero, revisión con el cliente | Alto | Medio — sin *Sprint Backlog* formal ni *Definition of Done* |
| **XP (Extreme Programming)** | TDD, integración continua, refactorización | Medio | Bajo — pruebas escritas después del código |
| **PSP (Personal Software Process)** | Registro de tiempos, defectos y estimaciones | Medio | Alto — bitácoras BIT-01 a BIT-12 sostenidas |
| **ISO/IEC 29110** | Perfil de ciclo de vida para muy pequeñas entidades | Bajo | Bajo — sin gestión de configuración formal |
| **ISO/IEC 25010** | Modelo de calidad de producto | Medio | Alto — 8 características evaluadas |
| **ISO/IEC 29119** | Proceso y documentación de pruebas | Bajo | Medio — sin plan de pruebas versionado |

La lectura crítica de esta tabla constituye el primer hallazgo del diagnóstico: **existía una brecha sistemática entre la metodología declarada y la metodología ejecutada**. El equipo creía trabajar con TDD e integración continua, pero en la práctica escribía las pruebas después del código y ejecutaba los despliegues de forma manual. Un proceso no se define por lo que se anuncia, sino por lo que se practica.

### 3.2. Diagnóstico del comportamiento del proceso (hallazgos)

El análisis de los 12 registros de bitácora, los 6 incidentes críticos y los resultados de la verificación arrojó ocho hallazgos que estructuran todo el ajuste posterior. Cada hallazgo se clasifica según el nivel de intervención requerido.

| ID | Hallazgo diagnosticado | Evidencia de origen | Causa raíz | Nivel de intervención |
| :---: | :--- | :--- | :--- | :---: |
| **H‑01** | El 59% de los defectos fueron errores de chequeo y lógica detectables en revisión de diseño | BIT-02, BIT-04, INC-01 | Ausencia de revisión de diseño previa a la codificación | Operativo |
| **H‑02** | Requisitos ambiguos generaron 45% de retrabajo en el módulo de comandas | BIT-03, LA-01 | Historias de usuario sin criterios de aceptación ejecutables | Operativo |
| **H‑03** | 6 incidentes críticos llegaron a etapas avanzadas sin detección temprana | Matriz INC-01 a INC-06 | Pruebas concentradas al final del ciclo | Técnico |
| **H‑04** | Cobertura de pruebas inicial del 41% con brechas en módulos fiscales | AA2-EV01 | Ausencia de umbral mínimo obligatorio de cobertura | Técnico |
| **H‑05** | Despliegues manuales con 4 intervenciones propensas a error por entrega | BIT-11, ADR-08 | Pipeline inexistente; build y publicación ejecutados a mano | Técnico |
| **H‑06** | Sin control de versiones del proceso ni de los artefactos de configuración | BIT-01 a BIT-12 | Gestión de configuración informal | Operativo |
| **H‑07** | Decisiones técnicas tomadas sin registro de alternativas evaluadas | ADR-01 a ADR-08 | ADR redactados a posteriori, no como decisión viva | Operativo |
| **H‑08** | Trazabilidad requisito–prueba–defecto reconstruida al final | AA1-EV03, AA2-EV01 | Matriz de trazabilidad no mantenida durante el ciclo | Operativo |

### 3.3. Aplicación del ciclo PHVA al ajuste del proceso

El ajuste no se ejecutó como una intervención única, sino como un ciclo de mejora continua conforme al modelo **PHVA (Planificar–Hacer–Verificar–Actuar)** de ISO 9001, aplicado sobre el propio proceso de desarrollo.

| Etapa PHVA | Actividad ejecutada en el ajuste | Entregable verificable |
| :---: | :--- | :--- |
| **Planificar** | Diagnóstico de los 8 hallazgos y formulación de las 8 solicitudes de cambio | Registro RCC-01 a RCC-08 |
| **Hacer** | Redefinición de la secuencia, aplicación de cambios operativos y técnicos | Proceso v2.0 y pipeline con puertas de calidad |
| **Verificar** | Medición de indicadores del proceso antes y después del ajuste | Tablero de 8 indicadores comparados |
| **Actuar** | Estandarización de lo logrado y definición de la siguiente iteración de mejora | Proceso versionado y backlog de mejora |

---

## 4. CAMBIOS PROPUESTOS EN LA SECUENCIA DE EJECUCIÓN DEL PROCESO

### 4.1. Secuencia de ejecución anterior (AS-IS, proceso v1.0)

La secuencia original era **lineal y secuencial**: cada fase se cerraba por completo antes de iniciar la siguiente, y la verificación se concentraba en un único bloque terminal. Este diseño explica por sí solo los hallazgos H-01 a H-05: cuando el defecto se descubre en la fase de pruebas, su costo de corrección es máximo y su causa raíz ya quedó enterrada bajo cientos de líneas de código.

| # | Fase v1.0 | Actividad principal | Entregable | Defecto de diseño del proceso |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Levantamiento | Entrevistas con el cliente y notas libres | Documento de requerimientos | Sin criterios de aceptación verificables |
| 2 | Análisis | Modelado de datos y flujos | Modelo entidad-relación | Sin revisión formal del modelo |
| 3 | Diseño | Definición de arquitectura | Diagrama de componentes | Sin evaluación de alternativas |
| 4 | Construcción | Codificación de módulos | Código fuente | Sin pruebas durante la construcción |
| 5 | Pruebas | Ejecución de pruebas al final | Informe de defectos | Detección tardía y costosa |
| 6 | Despliegue | Publicación manual en servidor | Aplicativo en producción | Sin automatización ni reversión |
| 7 | Cierre | Documentación y acta de entrega | Bitácoras y acta | Documentación reconstruida al final |

### 4.2. Secuencia de ejecución ajustada (TO-BE, proceso v2.0)

La nueva secuencia introduce tres transformaciones estructurales: **desplazamiento a la izquierda** de la verificación, **iteración corta con puertas de calidad** entre fases y **automatización obligatoria** de los controles repetibles. El proceso deja de ser una línea recta y se convierte en un ciclo con cinco puertas de salida obligatorias.

| # | Fase v2.0 | Cambio en la secuencia | Puerta de calidad de salida | Artefacto de control |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Descubrimiento | Se antepone la especificación por ejemplos antes de cualquier modelo | **G1** — Escenarios Gherkin aprobados por el cliente | Historias con criterios de aceptación |
| 2 | Análisis y diseño | Se incorpora revisión por pares y registro de alternativas | **G2** — Modelo revisado y ADR registrado | ADR y modelo validado |
| 3 | Construcción guiada por pruebas | La prueba se escribe antes que el código | **G3** — Prueba en rojo antes del código; cobertura de módulo ≥ 80% | Suite de pruebas unitarias |
| 4 | Verificación continua | Se ejecuta en cada integración, no al final | **G4** — Pipeline en verde con cobertura global ≥ 85% | Reporte de pipeline |
| 5 | Despliegue automatizado | Se sustituye la publicación manual por pipeline reproducible | **G5** — Smoke test post-despliegue aprobado | Imagen versionada y acta de despliegue |
| 6 | Retrospectiva y cierre | Se documenta en el momento, no al final | **G6** — Bitácora y lecciones registradas en la misma sesión | Bitácora BIT vigente |

![Secuencia de ejecución del proceso de desarrollo: comparativo entre la versión lineal 1.0 y la versión iterativa con puertas de calidad 2.0](assets/figuras/figura_1_secuencia_proceso.png)

*Figura 1. Reordenamiento de la secuencia de ejecución: la versión 1.0 concentraba la verificación en un bloque terminal; la versión 2.0 intercala seis puertas de calidad (G1–G6) y desplaza la detección de defectos hacia las fases tempranas.*

### 4.3. Justificación de cada reordenamiento

| Cambio en la secuencia | De (v1.0) | A (v2.0) | Fundamento técnico | Hallazgo resuelto |
| :--- | :--- | :--- | :--- | :---: |
| Especificación por ejemplos | Requisitos en texto libre | Escenarios Gherkin con *Given-When-Then* | Un criterio de aceptación ejecutable elimina la interpretación subjetiva | H-02 |
| Revisión de diseño por pares | Revisión inexistente | Puerta G2 con checklist de 12 puntos | El 59% de los defectos eran de chequeo y lógica, visibles en diseño | H-01 |
| Prueba antes del código | Pruebas posteriores | Ciclo rojo-verde-refactor | La prueba escrita antes define el contrato del componente | H-03 |
| Verificación en cada integración | Bloque terminal de pruebas | Pipeline en cada *push* | El defecto se corrige cuando todavía es barato | H-03 |
| Umbral de cobertura obligatorio | Cobertura medida pero no exigida | Bloqueo del *merge* bajo el umbral | Lo que no se exige, no se cumple | H-04 |
| Despliegue por pipeline | Publicación manual | Build, prueba y publicación automatizados | Elimina la variabilidad humana del despliegue | H-05 |
| Registro vivo de decisiones | ADR redactados al final | ADR creado en la puerta G2 | La decisión se documenta cuando aún importa | H-07 |
| Trazabilidad continua | Matriz reconstruida al cierre | Matriz actualizada por historia | La trazabilidad es un subproducto del trabajo, no una tarea aparte | H-08 |

---

## 5. DOCUMENTACIÓN DE LOS CAMBIOS

### 5.1. Registro de solicitudes de cambio del proceso (RCC)

Todo cambio en el proceso se tramitó como una solicitud formal, con origen trazable, responsable, estado y evidencia de cierre. Este registro es el corazón documental del ajuste: convierte una intención de mejora en un compromiso verificable.

| ID | Solicitud de cambio | Origen del hallazgo | Tipo de cambio | Responsable | Estado |
| :---: | :--- | :---: | :--- | :--- | :---: |
| **RCC‑01** | Adoptar especificación por ejemplos en Gherkin como criterio de entrada | H-02 | Operativo | Karen Campo | Cerrado |
| **RCC‑02** | Insertar revisión de diseño por pares con checklist antes de codificar | H-01 | Operativo | Karen Campo | Cerrado |
| **RCC‑03** | Establecer la obligatoriedad de prueba previa al código en módulos críticos | H-01, H-03 | Técnico | Karen Campo | Cerrado |
| **RCC‑04** | Implementar pipeline de integración continua con puertas de calidad | H-03, H-05 | Técnico | Karen Campo | Cerrado |
| **RCC‑05** | Fijar umbral mínimo de cobertura del 85% con bloqueo de integración | H-04 | Técnico | Karen Campo | Cerrado |
| **RCC‑06** | Formalizar la gestión de configuración y el versionado de artefactos | H-06 | Operativo | Karen Campo | Cerrado |
| **RCC‑07** | Institucionalizar el ADR como decisión viva en la puerta de diseño | H-07 | Operativo | Karen Campo | Cerrado |
| **RCC‑08** | Mantener la matriz de trazabilidad requisito–prueba–defecto por historia | H-08 | Operativo | Karen Campo | Cerrado |

### 5.2. Decisiones de arquitectura del proceso (PADR)

Así como el producto tiene sus ADR técnicos, el proceso tiene sus propias decisiones de arquitectura. Se registran cinco decisiones de proceso con sus alternativas evaluadas y su justificación.

| ID | Decisión de proceso | Alternativas evaluadas | Decisión adoptada | Justificación |
| :---: | :--- | :--- | :--- | :--- |
| **PADR‑01** | Modelo de ciclo de vida | Cascada pura / Scrum puro / Híbrido Scrum+XP+PSP | **Híbrido** | El equipo unipersonal requiere disciplina documental que la agilidad pura no impone |
| **PADR‑02** | Momento de la verificación | Bloque terminal / Por fase / Continuo en cada integración | **Continuo** | Reduce el costo de corrección y evita acumulación de defectos |
| **PADR‑03** | Nivel de automatización | Manual / Semiautomático / Pipeline completo | **Pipeline completo** | El despliegue manual fue causa directa de INC-06 y ADR-08 |
| **PADR‑04** | Umbral de cobertura | Sin umbral / 60% / 85% | **85%** | Equilibra rigor y esfuerzo; 60% dejaba descubiertos los módulos fiscales |
| **PADR‑05** | Registro de decisiones | Acta de reunión / Correo / ADR versionado | **ADR versionado** | Trazabilidad consultable y vinculada al código |

### 5.3. Control de versiones del proceso

| Elemento del proceso | Versión anterior | Versión ajustada | Cambio incorporado |
| :--- | :---: | :---: | :--- |
| Secuencia de fases | v1.0 — 7 fases lineales | v2.0 — 6 fases con 6 puertas | Desplazamiento a la izquierda e iteración |
| Especificación de requisitos | v1.0 — Texto libre | v2.0 — Gherkin | Criterios de aceptación ejecutables |
| Estrategia de pruebas | v1.0 — Al final del ciclo | v2.0 — Continua por cuadrantes | Detección temprana |
| Despliegue | v1.0 — Manual | v2.0 — Pipeline automatizado | Reproducibilidad |
| Gestión de configuración | v1.0 — Informal | v2.0 — Git con etiquetado semántico | Trazabilidad de versiones |
| Documentación de decisiones | v1.0 — Retrospectiva | v2.0 — ADR vivo | Registro oportuno |
| Gestión de defectos | v1.0 — Lista informal | v2.0 — Ciclo de vida con severidad | Priorización objetiva |
| Métricas del proceso | v1.0 — No medidas | v2.0 — 8 indicadores en tablero | Control basado en datos |

---

## 6. APLICACIÓN DE LOS CAMBIOS A NIVEL OPERATIVO

Los cambios operativos modifican **cómo trabajan las personas**: quién hace qué, cuándo se reúnen, qué se considera terminado y cómo fluye el trabajo. Sin este nivel, cualquier automatización técnica termina siendo un adorno.

### 6.1. Redefinición de roles y responsabilidades (matriz RACI)

| Actividad del proceso | Karen Campo (Líder QA) | Don Giuseppe Rossi (Cliente) | Mario Paccini (Chef) | Carlos Gómez (Cajero) |
| :--- | :---: | :---: | :---: | :---: |
| Especificación de criterios de aceptación | **R** | **A** | C | C |
| Revisión de diseño y registro de ADR | **R/A** | I | I | I |
| Construcción guiada por pruebas | **R/A** | I | I | I |
| Validación de usabilidad en cocina | C | I | **R/A** | I |
| Validación de flujo de caja y facturación | C | **A** | I | **R** |
| Aprobación de la puerta de despliegue | **R/A** | C | I | I |
| Retrospectiva y registro de lecciones | **R/A** | C | C | C |

*R = Responsable de ejecutar · A = Aprueba · C = Consultado · I = Informado.*

### 6.2. Ceremonias, cadencia y artefactos por evento

| Evento | Cadencia | Duración | Propósito | Artefacto generado |
| :--- | :--- | :---: | :--- | :--- |
| Refinamiento de requisitos | Por historia | 30 min | Convertir necesidad en escenario Gherkin | Historia con criterios de aceptación |
| Revisión de diseño | Por módulo | 45 min | Verificar modelo y registrar decisión | ADR y checklist de diseño |
| Sesión de construcción | Diaria | 3 h | Ciclo prueba-código-refactor | Código y pruebas unitarias |
| Integración continua | Por cada *push* | Automática | Validar puertas G3 y G4 | Reporte de pipeline |
| Revisión con el cliente | Semanal | 40 min | Validar incremento y ajustar alcance | Acta de revisión |
| Retrospectiva y bitácora | Por entrega | 30 min | Capitalizar lecciones del ciclo | Entrada BIT y lección aprendida |

### 6.3. Definición de Listo y Definición de Terminado

| Criterio | Definición de Listo (DoR) | Definición de Terminado (DoD) |
| :--- | :--- | :--- |
| **Requisito** | Escenario Gherkin redactado y aprobado por el cliente | Todos los escenarios del requisito ejecutados en verde |
| **Diseño** | Modelo de datos y ADR revisados en la puerta G2 | ADR vinculado al código y al commit |
| **Código** | Prueba escrita en rojo antes de la implementación | Revisión estática sin hallazgos bloqueantes |
| **Pruebas** | Casos de prueba derivados del escenario | Cobertura de módulo ≥ 80% y global ≥ 85% |
| **Datos** | Script de migración versionado | Migración aplicada y reversible verificada |
| **Documentación** | Bitácora abierta para la sesión | Entrada BIT cerrada con obstáculo y decisión |
| **Despliegue** | Imagen construida por el pipeline | Smoke test post-despliegue aprobado |

### 6.4. Política de flujo y límites de trabajo en curso

Se estableció una política de flujo explícita para evitar la multitarea y el trabajo parcial acumulado, que fue una de las causas del retrabajo registrado en las bitácoras.

| Política de flujo | Regla establecida | Efecto esperado |
| :--- | :--- | :--- |
| Límite de trabajo en curso | Máximo 2 historias simultáneas | Reduce cambios de contexto y trabajo a medias |
| Tamaño de historia | Máximo 2 días de esfuerzo | Facilita la revisión y la integración frecuente |
| Bloqueo de inicio | No inicia historia sin pasar la puerta G1 | Evita construir sobre requisitos ambiguos |
| Regla de terminado antes de empezar | No se inicia nueva historia con otra sin terminar | Elimina el inventario de trabajo parcial |
| Gestión de bloqueos | Todo bloqueo se registra con causa y responsable | Convierte el impedimento en dato medible |
| Política de defectos | Defecto crítico detiene la construcción | Prioriza la calidad sobre el avance aparente |

### 6.5. Gestión visual del tablero y ciclo de vida del defecto

El tablero pasó de tres columnas informales a un flujo de seis estados con políticas de transición documentadas, y el defecto adquirió un ciclo de vida con severidad y criterio de cierre.

| Estado del flujo | Política de entrada | Política de salida |
| :--- | :--- | :--- |
| Por especificar | Necesidad identificada | Escenario Gherkin aprobado |
| Listo | Cumple la Definición de Listo | Diseño revisado en G2 |
| En construcción | Prueba en rojo escrita | Prueba en verde y refactor aplicado |
| En verificación | Código integrado en la rama principal | Pipeline en verde con umbral de cobertura |
| En despliegue | Imagen construida y etiquetada | Smoke test aprobado |
| Cerrado | Criterios de aceptación validados | Bitácora y trazabilidad actualizadas |

| Severidad del defecto | Criterio de clasificación | Tiempo objetivo de corrección | Efecto en el flujo |
| :---: | :--- | :---: | :--- |
| **S1 Crítico** | Bloquea la operación o compromete datos fiscales | Inmediato | Detiene la construcción |
| **S2 Mayor** | Funcionalidad principal incorrecta sin pérdida de datos | 1 día | Prioridad sobre nuevas historias |
| **S3 Menor** | Desviación funcional con solución manual disponible | 3 días | Se planifica en la iteración |
| **S4 Cosmético** | Afectación visual o de texto sin impacto operativo | 10 días | Se agrupa en lote de mejora |

---

## 7. APLICACIÓN DE LOS CAMBIOS A NIVEL TÉCNICO

Los cambios técnicos modifican **cómo trabaja la máquina**: qué se automatiza, qué se estandariza, qué se mide y qué se bloquea cuando no cumple. Son los que hacen que el proceso ajustado no dependa de la memoria ni de la disciplina del momento.

### 7.1. Pipeline de integración continua con puertas de calidad

Se implementó un pipeline de cinco etapas que se ejecuta en cada integración. Cada etapa tiene un umbral objetivo y una herramienta concreta; ninguna etapa puede omitirse y cualquiera puede detener la integración.

![Pipeline de integración continua con las cinco puertas de calidad automatizadas, sus umbrales y las herramientas asociadas](assets/figuras/figura_2_pipeline_calidad.png)

*Figura 2. Pipeline de integración continua adoptado en el proceso v2.0: cinco etapas encadenadas con umbral de cumplimiento y bloqueo automático de la integración cuando una puerta no se satisface.*

| Etapa | Verificación ejecutada | Herramienta | Umbral de aceptación | Acción si falla |
| :---: | :--- | :--- | :--- | :--- |
| **E1** | Análisis estático y formato | ESLint y Prettier | 0 errores bloqueantes | Detiene el pipeline |
| **E2** | Pruebas unitarias y de integración | Node Test Runner | 100% de pruebas en verde | Detiene el pipeline |
| **E3** | Cobertura de código | c8 | Global ≥ 85% y módulo ≥ 80% | Bloquea la integración |
| **E4** | Construcción de imagen | Docker multi-stage | Imagen ≤ 200 MB y usuario no root | Detiene la publicación |
| **E5** | Despliegue y humo | Docker Compose y script de humo | Smoke test de 12 puntos aprobado | Revierte a la versión anterior |

### 7.2. Estandarización del código y control previo a la integración

| Control técnico | Implementación | Regla aplicada | Beneficio en el proceso |
| :--- | :--- | :--- | :--- |
| Formato automático | Prettier con configuración versionada | Comillas simples, ancho 100, punto y coma | Elimina discusiones de estilo en revisión |
| Análisis estático | ESLint con reglas de seguridad | Prohibido `eval` y variables implícitas | Detecta patrones de riesgo antes de ejecutar |
| Gancho previo a la integración | Hook de Git con lint y pruebas rápidas | Bloquea el commit si falla | Evita integrar código defectuoso |
| Convención de mensajes | Conventional Commits | Tipo, alcance y descripción obligatorios | Genera historial legible y trazable |
| Revisión por pares | Pull Request con plantilla | Checklist de 12 puntos obligatorio | Convierte la revisión en control verificable |
| Versionado semántico | Etiquetas mayor, menor y parche | Correspondencia con el incremento entregado | Permite revertir con precisión |

### 7.3. Estrategia de pruebas por cuadrantes

La estrategia de pruebas se reorganizó conforme a los cuatro cuadrantes Agile Testing, con el objetivo de cubrir el riesgo de negocio y el riesgo técnico sin duplicar esfuerzo.

| Cuadrante | Enfoque | Pruebas ejecutadas | Automatización | Frecuencia |
| :---: | :--- | :--- | :---: | :--- |
| **Q1** | Tecnología, apoyo al equipo | Unitarias y de componentes | Total | Cada integración |
| **Q2** | Negocio, apoyo al equipo | Funcionales y de aceptación por escenario | Alta | Cada historia |
| **Q3** | Negocio, crítica al producto | Aceptación de usuario y exploratorias | Manual | Cada entrega |
| **Q4** | Tecnología, crítica al producto | Carga, estrés, concurrencia y seguridad | Alta | Por hito |

### 7.4. Infraestructura, despliegue y reversión

| Ajuste técnico | Situación anterior | Situación ajustada | Métrica de mejora |
| :--- | :--- | :--- | :--- |
| Empaquetado de la aplicación | Imagen monolítica de 820 MB | Imagen multi-stage de 142 MB | −82.6% de peso |
| Tiempo de arranque en frío | 240 segundos | 3.8 segundos | −98.4% de tiempo |
| Usuario de ejecución | Root dentro del contenedor | Usuario sin privilegios | Superficie de ataque reducida |
| Procedimiento de reversión | Manual, sin versión previa garantizada | Etiqueta anterior con reversión en un comando | Recuperación verificada |
| Configuración de base de datos | Parámetros por defecto | Pool dimensionado y migraciones versionadas | Latencia 850 → 48.6 ms |
| Observabilidad | Sin registro estructurado | Logs con identificador de petición y nivel | Trazabilidad de incidentes |

### 7.5. Gestión de la configuración y trazabilidad

| Elemento configurado | Mecanismo de control | Identificador de versión | Artefacto de trazabilidad |
| :--- | :--- | :--- | :--- |
| Código fuente | Repositorio Git con rama principal protegida | Commit y etiqueta semántica | Historial de cambios |
| Requisitos | Escenarios Gherkin versionados | Código de historia y escenario | Matriz requisito–prueba |
| Casos de prueba | Suite automatizada en el repositorio | Identificador por escenario | Reporte de ejecución |
| Esquema de base de datos | Migraciones numeradas y reversibles | Número de migración | Bitácora de despliegue |
| Imagen de contenedor | Registro con etiqueta por versión | Etiqueta de imagen | Acta de despliegue |
| Documentación del proceso | Repositorio con la versión del proceso | v1.0 y v2.0 | Registro RCC |

---

## 8. SELECCIÓN DE BUENAS PRÁCTICAS DE CALIDAD SEGÚN LOS MARCOS DE TRABAJO

Las buenas prácticas incorporadas no se eligieron por moda: cada una se seleccionó de un marco de referencia reconocido, se justificó frente a un hallazgo concreto y se verificó con evidencia. La siguiente matriz es la respuesta directa al elemento «seleccionar buenas prácticas de calidad, de acuerdo con el referente de los marcos de trabajo».

| Buena práctica adoptada | Marco de referencia | Hallazgo que atiende | Evidencia de aplicación |
| :--- | :--- | :---: | :--- |
| Especificación por ejemplos en Gherkin | BDD / Agile Testing | H-02 | Escenarios aprobados por el cliente |
| Revisión de diseño por pares | ISO/IEC 29119 / PSP | H-01 | Checklist de 12 puntos diligenciado |
| Desarrollo guiado por pruebas | XP | H-01, H-03 | Ciclos rojo-verde-refactor registrados |
| Integración continua con puertas | XP / ISO/IEC 29110 | H-03, H-05 | Reportes de pipeline por integración |
| Umbral de cobertura obligatorio | ISO/IEC 25010 (mantenibilidad) | H-04 | Cobertura global del 87.4% |
| Refactorización continua | XP | H-01 | Reducción de duplicación en módulos |
| Registro de decisiones de arquitectura | ISO/IEC 42010 / PSP | H-07 | ADR-01 a ADR-08 y PADR-01 a PADR-05 |
| Gestión de configuración versionada | ISO/IEC 29110 | H-06 | Repositorio con etiquetado semántico |
| Matriz de trazabilidad viva | ISO/IEC 29119 | H-08 | Trazabilidad requisito–prueba–defecto |
| Análisis de causas raíz | ISO 9001 (PHVA) | Todos | 6 incidentes con causa raíz documentada |
| Pruebas de seguridad basadas en riesgo | OWASP Top 10 | H-03 | Auditoría con 0 vulnerabilidades críticas |
| Contenedores mínimos sin privilegios | CIS Benchmarks / OWASP | H-05 | Imagen Alpine con usuario no root |
| Métricas de proceso en tablero | PSP / ISO/IEC 25010 | Todos | Tablero de 8 indicadores comparados |

---

## 9. EVALUACIÓN DEL COMPORTAMIENTO DEL PROCESO AJUSTADO

### 9.1. Tablero de indicadores del proceso antes y después del ajuste

La verificación del ajuste se realizó comparando ocho indicadores del proceso entre la versión 1.0 y la versión 2.0. Los valores posteriores provienen de las mediciones consolidadas en **GA11-220501098-AA2-EV01** y del seguimiento de las bitácoras posteriores al ajuste.

![Tablero comparativo de los indicadores del proceso de desarrollo antes y después del ajuste](assets/figuras/figura_3_tablero_indicadores_proceso.png)

*Figura 3. Comportamiento del proceso antes y después del ajuste: los ocho indicadores muestran mejora sostenida, con la eficacia de remoción de defectos como indicador de mayor impacto.*

| Indicador del proceso | Definición | Proceso v1.0 | Proceso v2.0 | Variación |
| :--- | :--- | :---: | :---: | :---: |
| **Eficacia de remoción de defectos (DRE)** | Defectos removidos antes de producción sobre el total | 62.5% | **100%** | +37.5 puntos |
| **Cobertura de pruebas** | Líneas cubiertas sobre líneas ejecutables | 41.0% | **87.4%** | +46.4 puntos |
| **Defectos escapados a producción** | Defectos hallados por el usuario final | 3 | **0** | −100% |
| **Retrabajo por requisitos ambiguos** | Esfuerzo de rehacer sobre esfuerzo total | 45% | **18%** | −60% relativo |
| **Defectos detectados en revisión de diseño** | Hallazgos previos a la codificación | 0 | **14** | Detección temprana |
| **Lead time de una historia** | Días desde el inicio hasta el cierre | 6.5 | **3.2** | −50.8% |
| **Frecuencia de despliegue** | Entregas publicadas por semana | 1 | **5** | +400% |
| **Tiempo de integración** | Duración del pipeline completo | 8 min manual | **4 min 20 s** | −45.8% |

### 9.2. Análisis del comportamiento observado

El comportamiento del proceso ajustado muestra cuatro efectos que merecen interpretación técnica, no solo celebración:

1. **El desplazamiento a la izquierda funcionó como se esperaba.** Los 14 defectos detectados en revisión de diseño son defectos que en la versión 1.0 habrían llegado a pruebas o a producción. Su detección temprana es la causa directa de que el DRE pasara del 62.5% al 100% sin aumentar el esfuerzo total.
2. **La cobertura dejó de ser un número decorativo.** Al convertir el 85% en una puerta de bloqueo, la cobertura pasó del 41% al 87.4% en el mismo ciclo en que se automatizó la medición. La lección es clara: un indicador que no bloquea nada no es un control, es una estadística.
3. **La reducción del lead time no vino de trabajar más rápido, sino de esperar menos.** Menos trabajo en curso, historias más pequeñas y revisión inmediata eliminaron las colas que consumían la mayor parte del tiempo de ciclo.
4. **El proceso ajustado sigue teniendo un límite.** El retrabajo del 18% restante proviene de cambios genuinos de alcance solicitados por el cliente, no de defectos del proceso. Es un costo legítimo del negocio, no un desperdicio de calidad, y por eso no se persigue eliminarlo por completo.

### 9.3. Grado de madurez del proceso por área

| Área de proceso | Nivel inicial | Nivel ajustado | Justificación de la valoración |
| :--- | :---: | :---: | :--- |
| Gestión de requisitos | 2 | 4 | Criterios de aceptación ejecutables y trazables |
| Planificación y seguimiento | 2 | 3 | Tablero con políticas, aún sin estimación estadística |
| Aseguramiento de la calidad | 1 | 4 | Puertas automatizadas y umbrales obligatorios |
| Gestión de la configuración | 1 | 4 | Repositorio versionado con etiquetado semántico |
| Verificación y validación | 2 | 4 | Estrategia por cuadrantes y evidencia por puerta |
| Gestión de defectos | 1 | 3 | Ciclo de vida con severidad; falta análisis estadístico |
| Mejora continua | 1 | 3 | PHVA aplicado por entrega; falta institucionalizar |

*Escala de referencia: 1 = inicial, 2 = repetible, 3 = definido, 4 = gestionado, 5 = optimizado.*

---

## 10. CONCLUSIONES

1. El diagnóstico del proceso demostró que la brecha entre la metodología declarada y la metodología ejecutada era la causa estructural de los ocho hallazgos identificados: el equipo anunciaba TDD e integración continua mientras escribía pruebas al final y desplegaba a mano. Reconocer esa brecha fue la condición para poder corregirla.
2. La redefinición de la secuencia de ejecución —de siete fases lineales a seis fases con seis puertas de calidad— desplazó la verificación hacia las fases tempranas y permitió que los defectos se detectaran cuando su corrección todavía era barata. Los 14 hallazgos en revisión de diseño y el DRE del 100% son la prueba de ese desplazamiento.
3. La documentación formal del cambio mediante ocho solicitudes RCC, cinco decisiones de proceso PADR y un control de versiones de la v1.0 a la v2.0 convirtió una intención de mejora en un compromiso auditable, con origen, responsable, estado y evidencia de cierre para cada ajuste.
4. La aplicación de los cambios operativos (roles, ceremonias, Definición de Listo y de Terminado, límites de trabajo en curso, ciclo de vida del defecto) y de los cambios técnicos (pipeline de cinco etapas, estandarización con ganchos, estrategia por cuadrantes, contenedores mínimos, gestión de configuración) demostró que la mejora del proceso exige intervenir simultáneamente en las personas y en las máquinas.
5. La selección de trece buenas prácticas, cada una anclada a un marco de referencia reconocido y a un hallazgo concreto, evitó la adopción decorativa de prácticas de moda y garantizó que cada control tuviera una razón de ser y una evidencia de aplicación.
6. El proceso ajustado alcanzó cobertura del 87.4%, cero defectos escapados a producción, lead time reducido a la mitad y frecuencia de despliegue multiplicada por cinco, acreditando que la aprendiz **Karen Yuliana Campo** posee la competencia para auditar, rediseñar y verificar procesos de desarrollo bajo estándares internacionales de calidad.

---

<div class="firmas">

<div class="firmas-titulo">Constancia de socialización y aprobación técnica</div>

<table class="firmas-tabla">
  <tr>
    <td>
      <div class="firma-linea"></div>
      <div class="firma-nombre">KAREN YULIANA CAMPO</div>
      <div class="firma-rol">Aprendiz Tecnóloga en ADSO &mdash; Ficha 3186681</div>
      <div class="firma-rol">Líder de Desarrollo y Aseguramiento QA</div>
    </td>
    <td>
      <div class="firma-linea"></div>
      <div class="firma-nombre">DON GIUSEPPE ROSSI</div>
      <div class="firma-rol">Representante Legal / Gerente</div>
      <div class="firma-rol">Pizzería Gourmet Bella Italia Popayán</div>
    </td>
  </tr>
</table>

<div class="firmas-lugar">Popayán, Cauca &mdash; 27 de noviembre de 2026</div>

</div>
