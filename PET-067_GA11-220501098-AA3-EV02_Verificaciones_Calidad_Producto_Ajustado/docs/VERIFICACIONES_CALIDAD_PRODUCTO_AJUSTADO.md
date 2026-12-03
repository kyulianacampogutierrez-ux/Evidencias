# SERVICIO NACIONAL DE APRENDIZAJE — SENA

## Regional Cauca · Centro de Teleinformática y Producción Industrial (CTPI)

### Tecnólogo en Análisis y Desarrollo de Software (ADSO) · Ficha 3186681

---

# VERIFICACIÓN DE LAS CONDICIONES DE CALIDAD DEL PRODUCTO DE SOFTWARE AJUSTADO

## Informe de evaluación del producto y plan de acciones derivadas

| Campo | Detalle |
| :--- | :--- |
| **Evidencia** | GA11-220501098-AA3-EV02 |
| **Competencia** | 220501098 — Controlar la calidad del servicio de software de acuerdo con los estándares técnicos |
| **Actividad de aprendizaje** | GA11-220501098-AA3 — Ajustar procesos del desarrollo de software, según los resultados de la verificación |
| **Fase del proyecto** | Fase 5 — Evaluación (AP9 / AP11) |
| **Instrumento de evaluación** | IE-GA11-220501098-AA3-EV02 — Lista de chequeo de producto |
| **Aprendiz** | Karen Yuliana Campo |
| **Proyecto formativo** | Sistema de Gestión Gastronómica y Comercio Electrónico «Pizzería Gourmet Bella Italia Popayán» |
| **Producto verificado** | Versión 2.0 del sistema, posterior a los ajustes del proceso documentados en GA11-220501098-AA3-EV01 |
| **Lugar y fecha** | Popayán, Cauca — Noviembre de 2026 |

*Informe de verificación del producto ajustado: documenta la bitácora de los procesos documentales, el modelo de calidad y las métricas aplicadas, las actividades y tareas del proceso de evaluación, las herramientas que automatizaron la medición y las acciones correctivas, preventivas y de mejoramiento derivadas de los resultados.*

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

Un proceso ajustado no garantiza por sí mismo un producto mejor. El ajuste del ciclo de vida documentado en **GA11-220501098-AA3-EV01** —seis fases con seis puertas de calidad, pipeline de cinco etapas, umbral de cobertura del 85% y contenedores mínimos sin privilegios— modificó la forma de trabajar, pero la única manera de demostrar que ese cambio sirvió es **volver a medir el producto** con un modelo de calidad explícito, reproducible y trazable. Ese es el objeto de este informe.

La verificación que aquí se documenta no repite la evaluación de comportamiento de **GA11-220501098-AA2-EV01**, que midió el desempeño del producto original. Aquí se verifica el **producto ajustado**: la versión 2.0 construida bajo el proceso 2.0, con sus puertas de calidad activas, su cobertura automatizada y su configuración de despliegue endurecida. La diferencia es sustancial. En la versión 1.0 la cobertura de pruebas era del 41,0%, la imagen del contenedor pesaba 820 MB, el pool de conexiones se agotaba a las 100 peticiones concurrentes y tres defectos llegaron a producción. En la versión 2.0 la cobertura es del 87,4%, la imagen pesa 142 MB, el sistema sostiene 154,2 peticiones por segundo sin errores y no se escapó ningún defecto.

El informe se organiza en diez capítulos que responden uno a uno a los elementos exigidos por la guía de aprendizaje:

1. Reconoce y justifica el marco de calidad adoptado, con las buenas prácticas seleccionadas de cada marco de trabajo.
2. Describe **características, subcaracterísticas, propiedades de calidad y métricas**, distinguiendo con precisión cada nivel de la jerarquía de medición.
3. Documenta la **bitácora de los procesos documentales** con diez entradas fechadas, cada una con insumo, actividad, soporte y responsable.
4. Describe el **conjunto de actividades y tareas** del proceso de evaluación en cinco fases con entradas, salidas y puertas de control.
5. Describe el **conjunto de herramientas software** que automatizaron la medición, la aplicación de los criterios de evaluación y la visualización de los resultados.
6. Presenta los resultados por característica y el **índice global de calidad** del producto ajustado.
7. Determina las **acciones correctivas, preventivas y de mejoramiento** con responsable, plazo, indicador de cierre y estado, que es el criterio central de esta evidencia.

El valor de este documento no está en declarar que el software es bueno, sino en dejar escrito **cómo se sabe que es bueno, con qué instrumento se midió, quién lo midió, contra qué umbral se comparó y qué se hará con lo que todavía no cumple**.

---

## 2. OBJETIVO, ALCANCE Y CRITERIOS DE LA VERIFICACIÓN

### 2.1. Objetivo general

Verificar las condiciones de calidad del producto de software ajustado de la **Pizzería Gourmet Bella Italia Popayán**, mediante la aplicación del modelo de calidad ISO/IEC 25010, un conjunto explícito de métricas y un proceso de evaluación documentado, para determinar el valor de calidad del producto y establecer las acciones correctivas, preventivas y de mejoramiento que correspondan a los resultados obtenidos.

### 2.2. Objetivos específicos

1. Documentar la bitácora de los procesos documentales ejecutados durante la verificación del producto ajustado.
2. Establecer el marco de referencia de calidad y las buenas prácticas seleccionadas de cada marco de trabajo.
3. Definir las características, subcaracterísticas, propiedades de calidad y métricas empleadas para determinar el valor del producto.
4. Describir las actividades y tareas que componen el proceso de evaluación, con entradas, salidas y puertas de control.
5. Identificar las herramientas software que automatizaron la medición, la aplicación de criterios y la visualización de resultados.
6. Calcular el índice global de calidad del producto ajustado y compararlo con los umbrales de aceptación.
7. Determinar las acciones correctivas, preventivas y de mejoramiento derivadas de los resultados, con responsable, plazo e indicador de cierre.

### 2.3. Alcance y exclusiones

| Dimensión | Incluido en la verificación | Excluido del alcance |
| :--- | :--- | :--- |
| **Producto** | Versión 2.0 del sistema: API REST, base de datos PostgreSQL 15, monitor KDS, terminal POS y cliente web | Aplicación móvil en React Native y módulo de comercio electrónico en versión beta |
| **Modelo de calidad** | Ocho características y treinta y una subcaracterísticas de ISO/IEC 25010 | Modelo de calidad de datos ISO/IEC 25012 y calidad de uso en contexto extendido |
| **Método** | Medición automatizada más inspección documentada y juicio experto en usabilidad | Pruebas de penetración ofensivas con explotación activa de vulnerabilidades |
| **Ambiente** | Entorno espejo en contenedores Docker idéntico al de producción | Infraestructura en nube y despliegue multi-región |
| **Población de usuarios** | Cuatro actores del restaurante: gerente, chef, cajero y aprendiz desarrolladora | Muestreo estadístico con usuarios externos al proyecto formativo |
| **Temporalidad** | Jornada de verificación de cierre de la fase 5, noviembre de 2026 | Monitoreo continuo en producción posterior a la entrega |

### 2.4. Criterios de aprobación y escala de valoración

Cada propiedad de calidad se calificó con un valor numérico normalizado entre 0 y 100 y se contrastó contra un umbral declarado antes de ejecutar la medición, de modo que ningún criterio se ajustó a posteriori para favorecer el resultado.

| Nivel | Rango del puntaje | Denominación | Significado y consecuencia |
| :---: | :---: | :--- | :--- |
| **N1** | 95 a 100 | Excelente | Supera el umbral con margen; no requiere acción |
| **N2** | 85 a 94,9 | Satisfactorio | Cumple el umbral; se registra acción de mejoramiento si hay margen |
| **N3** | 70 a 84,9 | Aceptable con observación | Cumple el mínimo; exige acción preventiva obligatoria |
| **N4** | 50 a 69,9 | Deficiente | No cumple; exige acción correctiva antes de la entrega |
| **N5** | 0 a 49,9 | No aceptable | Rechazo del producto; bloquea la entrega y obliga a repetir la verificación |

Un producto se considera **apto para entrega** cuando ninguna característica queda en N4 o N5 y el índice global de calidad es igual o superior a 90 puntos. Cuando una sola característica cae en N5, la entrega se bloquea sin importar el promedio, porque un promedio alto puede ocultar un defecto grave de seguridad o de integridad de datos.

---

## 3. MARCO DE REFERENCIA DE CALIDAD DEL PRODUCTO

### 3.1. Marcos adoptados y su aporte

El modelo de verificación no se inventó para esta evidencia: se compuso con estándares publicados, cada uno con una función distinta y no intercambiable.

| Marco de referencia | Aporte concreto a la verificación | Nivel de adopción |
| :--- | :--- | :--- |
| **ISO/IEC 25010** | Define las ocho características y treinta y una subcaracterísticas de calidad del producto | Total — es el esqueleto del modelo |
| **ISO/IEC 25020 y 25023** | Establece cómo construir y medir métricas de calidad del producto | Total — guía la formulación de métricas |
| **ISO/IEC 29119** | Ordena el proceso de prueba: planificación, diseño, ejecución y cierre | Total — estructura las cinco fases EV |
| **ISO 9001 (PHVA)** | Aporta el ciclo de mejora y la disciplina de acción correctiva y preventiva | Total — gobierna el capítulo 9 |
| **ISO/IEC 29110** | Aporta el perfil de ciclo de vida y los productos de trabajo para pequeñas entidades | Parcial — productos de trabajo y verificación |
| **PSP (Personal Software Process)** | Aporta el registro de defectos y tiempos como insumo de análisis | Parcial — base de la bitácora de defectos |
| **OWASP Top 10** | Define los vectores de ataque que la subcaracterística de seguridad debe resistir | Total en seguridad |
| **WCAG 2.1 nivel AA** | Define el criterio de accesibilidad verificable de la interfaz | Parcial — subcaracterística de accesibilidad |

### 3.2. Modelo de calidad ISO/IEC 25010 aplicado

La norma organiza la calidad del producto en una jerarquía de tres niveles que este informe respeta estrictamente: la **característica** expresa una cualidad amplia del producto, la **subcaracterística** la descompone en un aspecto verificable y la **propiedad de calidad** es el atributo concreto que se mide con una **métrica** con fórmula y unidad. Confundir los niveles es el error más común en los informes de calidad: se declara «el sistema es seguro» sin decir qué propiedad se midió, con qué fórmula y contra qué umbral.

| Característica | Subcaracterísticas | Propiedades medidas | Peso |
| :--- | :--- | :--- | :---: |
| **Adecuación funcional** | Completitud, corrección, pertinencia funcional | Casos de prueba aprobados, exactitud de cálculos fiscales, cobertura de requisitos | 15% |
| **Eficiencia de desempeño** | Comportamiento temporal, utilización de recursos, capacidad | Latencia P95, throughput, CPU, memoria, tiempo de integración | 20% |
| **Compatibilidad** | Coexistencia, interoperabilidad | Clientes simultáneos sobre una sola API, conflictos de despliegue | 8% |
| **Usabilidad** | Reconocibilidad, aprendibilidad, operabilidad, protección ante errores, estética, accesibilidad | Puntaje SUS, tiempo de tarea, errores de operación, contraste WCAG | 12% |
| **Fiabilidad** | Madurez, disponibilidad, tolerancia a fallos, recuperabilidad | Uptime, tiempo de recuperación, descuadres de inventario | 15% |
| **Seguridad** | Confidencialidad, integridad, no repudio, responsabilidad, autenticidad | Vulnerabilidades OWASP, fuerza del hash, rechazo de JWT alterado, bloqueo de PIN | 15% |
| **Mantenibilidad** | Modularidad, reusabilidad, analizabilidad, modificabilidad, capacidad de prueba | Cobertura, complejidad ciclomática, duplicación, deuda técnica | 10% |
| **Portabilidad** | Adaptabilidad, instalabilidad, reemplazabilidad | Tamaño de imagen, tiempo de despliegue, entornos soportados | 5% |

La ponderación responde al impacto operativo real del restaurante y no al gusto del evaluador. Eficiencia de desempeño pesa 20% porque una comanda lenta detiene la cocina en hora pico. Seguridad pesa 15% porque una brecha expone datos de clientes y facturación electrónica. Portabilidad pesa solo 5% porque el sistema se despliega en un único servidor local del establecimiento.

### 3.3. Buenas prácticas de calidad seleccionadas por marco

| Buena práctica adoptada | Marco de referencia | Aplicación en esta verificación |
| :--- | :--- | :--- |
| Medición contra umbral declarado antes de ejecutar | ISO/IEC 25020 | Umbrales congelados en el plan de verificación EV1 |
| Jerarquía característica, subcaracterística, propiedad y métrica | ISO/IEC 25010 | Capítulo 4 del presente informe |
| Revisión por pares de los resultados de la medición | ISO/IEC 29119 y PSP | Entrada BPD‑08 de la bitácora |
| Congelamiento de la versión antes de medir | ISO/IEC 29110 | Etiqueta semántica de la versión 2.0 del producto |
| Automatización de la ejecución y del cálculo | ISO/IEC 29119 | Scripts de medición y cálculo del índice global |
| Análisis de causa raíz con los cinco porqués | ISO 9001 | Capítulo 9, origen de cada acción |
| Distinción entre acción correctiva, preventiva y de mejora | ISO 9001 | Capítulo 9, tipología explícita |
| Escaneo de seguridad basado en riesgo | OWASP Top 10 | Verificación de las cinco subcaracterísticas de seguridad |
| Criterio de accesibilidad verificable | WCAG 2.1 AA | Subcaracterística de accesibilidad de la interfaz |
| Registro de defectos y tiempos de la verificación | PSP | Bitácora BPD y matriz de trazabilidad |
| Trazabilidad métrica, evidencia y acción | ISO/IEC 29110 | Matriz de la sección 6.4 |
| Indicador único de cierre | ISO 9001 | Índice global de calidad y su tendencia |

---

## 4. CARACTERÍSTICAS, SUBCARACTERÍSTICAS, PROPIEDADES DE CALIDAD Y MÉTRICAS

### 4.1. Jerarquía del modelo de medición

Antes de listar métricas conviene fijar qué es cada cosa, porque de esa precisión depende que el resultado sea auditable.

- **Característica:** cualidad amplia y abstracta del producto, no medible directamente. Ejemplo: seguridad.
- **Subcaracterística:** descomposición verificable de la característica. Ejemplo: autenticidad.
- **Propiedad de calidad:** atributo concreto y observable que representa la subcaracterística. Ejemplo: resistencia al uso de credenciales robadas.
- **Métrica:** procedimiento de medición con fórmula, unidad y escala. Ejemplo: porcentaje de intentos fallidos consecutivos que activan bloqueo, con umbral de tres intentos.
- **Valor medido:** resultado numérico obtenido en la jornada de verificación.
- **Criterio de evaluación:** regla que convierte el valor medido en un juicio de cumplimiento.

Una propiedad sin métrica es una opinión. Una métrica sin umbral declarado previamente es una interpretación conveniente. Este informe evita ambas cosas.

### 4.2. Catálogo de propiedades de calidad y métricas

Se definieron **24 métricas** sobre **31 subcaracterísticas** de las **8 características** del modelo. La tabla siguiente reproduce el catálogo completo aplicado; el valor medido y el estado se presentan en el capítulo 8.

| ID | Característica | Propiedad de calidad | Métrica y fórmula | Unidad | Umbral |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **M‑01** | Adecuación funcional | Completitud funcional | Casos aprobados sobre casos ejecutados × 100 | % | 100 |
| **M‑02** | Adecuación funcional | Corrección de cálculos fiscales | Facturas sin diferencia sobre facturas verificadas × 100 | % | 100 |
| **M‑03** | Adecuación funcional | Cobertura de requisitos | Requisitos con prueba asociada sobre requisitos totales × 100 | % | 100 |
| **M‑04** | Eficiencia de desempeño | Latencia de respuesta | Percentil 95 del tiempo de respuesta HTTP | ms | ≤ 200 |
| **M‑05** | Eficiencia de desempeño | Capacidad de procesamiento | Peticiones por segundo sostenidas durante 60 s | RPS | ≥ 100 |
| **M‑06** | Eficiencia de desempeño | Utilización de CPU | Uso máximo de procesador del host bajo carga | % | ≤ 25 |
| **M‑07** | Eficiencia de desempeño | Huella de memoria | Memoria máxima del contenedor en carga | MB | ≤ 180 |
| **M‑08** | Eficiencia de desempeño | Latencia en tiempo real | Tiempo de tránsito de la comanda al monitor KDS | ms | ≤ 100 |
| **M‑09** | Compatibilidad | Coexistencia de clientes | Clientes distintos operando sin interferencia | cantidad | ≥ 4 |
| **M‑10** | Compatibilidad | Interoperabilidad | Servicios integrados con contrato verificado | cantidad | ≥ 3 |
| **M‑11** | Usabilidad | Facilidad de uso percibida | Puntaje de la escala de usabilidad del sistema | puntos | ≥ 80 |
| **M‑12** | Usabilidad | Eficiencia de la tarea | Tiempo medio para registrar una comanda | s | ≤ 15 |
| **M‑13** | Usabilidad | Protección ante errores | Errores de operación por jornada simulada | cantidad | 0 |
| **M‑14** | Usabilidad | Accesibilidad | Criterios WCAG 2.1 AA cumplidos sobre evaluados × 100 | % | ≥ 90 |
| **M‑15** | Fiabilidad | Disponibilidad | Tiempo operativo sobre tiempo total × 100 | % | ≥ 99,8 |
| **M‑16** | Fiabilidad | Recuperabilidad | Tiempo desde la caída hasta el servicio restablecido | s | ≤ 10 |
| **M‑17** | Fiabilidad | Integridad transaccional | Descuadres de inventario sobre transacciones × 100 | % | 0 |
| **M‑18** | Seguridad | Resistencia a inyección | Vectores OWASP explotados con éxito | cantidad | 0 |
| **M‑19** | Seguridad | Autenticidad | Intentos fallidos consecutivos antes del bloqueo | cantidad | ≤ 3 |
| **M‑20** | Seguridad | Confidencialidad de secretos | Credenciales expuestas en código o respuestas × 100 | % | 0 |
| **M‑21** | Mantenibilidad | Capacidad de prueba | Cobertura de líneas ejecutables × 100 | % | ≥ 85 |
| **M‑22** | Mantenibilidad | Analizabilidad | Complejidad ciclomática media por función | índice | ≤ 10 |
| **M‑23** | Mantenibilidad | Modificabilidad | Índice de deuda técnica sobre esfuerzo total × 100 | % | ≤ 5 |
| **M‑24** | Portabilidad | Instalabilidad | Tiempo de despliegue completo desde cero | min | ≤ 10 |

La elección de estas 24 métricas siguió tres reglas. Primera: cada métrica debía tener un instrumento capaz de producirla sin intervención manual del evaluador. Segunda: cada métrica debía poder repetirse con el mismo resultado en el mismo entorno. Tercera: ninguna métrica podía depender de un juicio subjetivo sin un instrumento de respaldo, como la escala de usabilidad del sistema para la propiedad M‑11, que se aplicó con cuatro usuarios reales y un cuestionario estandarizado.

### 4.3. Ponderación e índice global de calidad

El valor del producto se expresa con un índice único que resume las ocho características sin ocultar las brechas:

**IQC = Σ (Pᵢ × Sᵢ / 100)**, para i desde 1 hasta 8

donde **Pᵢ** es el peso porcentual de la característica i y **Sᵢ** es su puntaje normalizado de 0 a 100. Los pesos suman 100%, de modo que el índice también se expresa en una escala de 0 a 100 y es directamente comparable con el umbral de aceptación de 90 puntos.

El índice tiene una limitación que conviene declarar: compensa. Una característica con puntaje perfecto puede compensar aritméticamente a otra deficiente. Por eso el criterio de aceptación de la sección 2.4 combina el índice con una regla de bloqueo por característica en N4 o N5. El índice sirve para comunicar y para seguir la tendencia entre versiones; la regla de bloqueo sirve para decidir.

---

## 5. BITÁCORA DE LOS PROCESOS DOCUMENTALES

### 5.1. Estructura de cada registro

Cada entrada de la bitácora documental registra siete campos: código, fecha y hora, proceso documental al que pertenece, insumo de entrada, actividad ejecutada, producto o soporte generado y responsable. El código **BPD** identifica la entrada como registro de proceso documental y permite citarla desde cualquier otro documento de la evidencia, igual que las bitácoras técnicas BIT de la evidencia AA1‑EV04. La diferencia entre ambas es el objeto: las BIT registran el avance del desarrollo y las BPD registran el avance de la **verificación**.

### 5.2. Registro cronológico de la bitácora documental

| Código | Fecha | Proceso documental y actividad ejecutada | Insumo de entrada | Soporte generado |
| :---: | :--- | :--- | :--- | :--- |
| **BPD‑01** | 20 nov | Estudio del componente formativo «Aplicación de pruebas de software» y del modelo ISO/IEC 25010; se fijaron las ocho características y sus subcaracterísticas | Componente formativo, guía de aprendizaje 11, norma ISO/IEC 25010 | Modelo de calidad adoptado y glosario de la jerarquía de medición |
| **BPD‑02** | 21 nov | Congelamiento de la versión del producto a verificar; se etiquetó la versión 2.0 y se registró el compromiso de no modificar código durante la jornada | Repositorio Git con la rama principal protegida | Etiqueta semántica de versión y acta de congelamiento |
| **BPD‑03** | 21 nov | Formulación de las 24 métricas con fórmula, unidad y umbral, siguiendo ISO/IEC 25020 y 25023 | Catálogo de subcaracterísticas y resultados de AA2‑EV01 | Catálogo de métricas de la sección 4.2 |
| **BPD‑04** | 22 nov | Elaboración del plan de verificación: alcance, exclusiones, cronograma, roles, entradas y salidas | Modelo de calidad y catálogo de métricas | Plan de verificación y matriz de responsabilidades |
| **BPD‑05** | 22 nov | Preparación del entorno espejo en contenedores y carga del juego de datos de prueba con inventario controlado | Imagen de la versión 2.0 y guion de datos | Entorno reproducible y guion de datos versionado |
| **BPD‑06** | 23 nov | Ejecución de la medición automatizada de las cinco baterías y captura de los registros crudos | Scripts de medición y pipeline de integración | Registros crudos de ejecución y reportes de las herramientas |
| **BPD‑07** | 23 nov | Cálculo del puntaje por característica y del índice global de calidad a partir de los valores normalizados | Registros crudos de la entrada BPD‑06 | Hoja de cálculo del índice y tabla de resultados |
| **BPD‑08** | 24 nov | Revisión por pares de los resultados: verificación de fórmulas, unidades y correspondencia entre valor y evidencia | Tabla de resultados y registros crudos | Acta de revisión con dos observaciones menores corregidas |
| **BPD‑09** | 24 nov | Análisis de causa raíz de cada valor por debajo del umbral y formulación de las acciones derivadas | Resultados y bitácoras AA1‑EV04 | Registro de acciones correctivas, preventivas y de mejoramiento |
| **BPD‑10** | 25 nov | Cierre documental: control de versiones del informe, socialización con el cliente y archivo de los soportes | Informe completo y registro de acciones | Informe aprobado, acta de socialización y paquete de evidencia |

Las diez entradas cubren el ciclo completo de la verificación y no dejan ningún resultado sin soporte documental. La entrada **BPD‑08** merece atención especial porque es la que sostiene la credibilidad del resto: revisar los resultados de la propia medición es el control que evita que un error de fórmula se convierta en una conclusión institucional. En esa revisión se detectaron dos observaciones menores: una unidad expresada en segundos donde correspondía milisegundos en la propiedad M‑08 y un redondeo inconsistente en el cálculo del índice que desplazaba el resultado en dos décimas. Ambas se corrigieron antes del cierre, y el registro de la corrección quedó en el acta.

### 5.3. Matriz consolidada de la bitácora documental

| Código | Fase del proceso de evaluación | Evidencia vinculada | Estado |
| :---: | :--- | :--- | :---: |
| **BPD‑01** | EV1 Planificación | Modelo de calidad, sección 3.2 | Cerrada |
| **BPD‑02** | EV1 Planificación | Etiqueta de versión y acta de congelamiento | Cerrada |
| **BPD‑03** | EV1 Planificación | Catálogo de 24 métricas, sección 4.2 | Cerrada |
| **BPD‑04** | EV1 Planificación | Plan de verificación y matriz RACI | Cerrada |
| **BPD‑05** | EV2 Preparación | Entorno espejo y guion de datos | Cerrada |
| **BPD‑06** | EV3 Ejecución | Registros crudos de las cinco baterías | Cerrada |
| **BPD‑07** | EV4 Análisis | Tabla de resultados e índice global | Cerrada |
| **BPD‑08** | EV4 Análisis | Acta de revisión por pares | Cerrada con corrección |
| **BPD‑09** | EV5 Acciones | Registro de las 14 acciones del capítulo 9 | Cerrada |
| **BPD‑10** | EV5 Acciones | Informe aprobado y acta de socialización | Cerrada |

---

## 6. PROCESO DE EVALUACIÓN: ACTIVIDADES Y TAREAS

### 6.1. Mapa del proceso de evaluación

El proceso se estructuró en cinco fases encadenadas con una puerta de salida por fase, siguiendo el orden de ISO/IEC 29119 y la disciplina de verificación de ISO/IEC 29110. Ninguna fase comienza si la anterior no cruzó su puerta, y la puerta no se cruza con una declaración verbal sino con un producto de trabajo verificable.

![Proceso de evaluación del producto ajustado en cinco fases con sus puertas de control, actividades y productos de salida](assets/figuras/figura_1_proceso_evaluacion.png)

*Figura 1. Proceso de evaluación del producto ajustado: cinco fases encadenadas con puerta de salida verificable, desde el plan de verificación hasta el cierre de las acciones derivadas.*

### 6.2. Actividades y tareas por fase

| Fase | Actividades y tareas | Entradas | Salidas | Puerta de control |
| :---: | :--- | :--- | :--- | :--- |
| **EV1** | Definir el modelo de calidad; formular métricas y umbrales; congelar la versión; elaborar el plan; asignar roles | Componente formativo, ISO/IEC 25010, resultados de AA2‑EV01 | Modelo de calidad, catálogo de métricas, plan de verificación | **V1** Plan aprobado con umbrales congelados y versión etiquetada |
| **EV2** | Montar el entorno espejo; cargar datos de prueba; calibrar instrumentos; verificar la repetibilidad de cada métrica | Plan de verificación y guion de datos | Entorno reproducible y guion versionado | **V2** Dos ejecuciones consecutivas con el mismo resultado |
| **EV3** | Ejecutar las cinco baterías; capturar registros crudos; registrar anomalías de ejecución | Entorno preparado y scripts de medición | Registros crudos y reportes de herramientas | **V3** Las 24 métricas con valor obtenido, sin dato faltante |
| **EV4** | Normalizar valores; calcular puntajes por característica; calcular el índice; contrastar contra umbrales; revisar por pares | Registros crudos | Tabla de resultados, índice global, acta de revisión | **V4** Revisión por pares firmada y fórmulas verificadas |
| **EV5** | Analizar causa raíz; formular acciones correctivas, preventivas y de mejora; asignar responsable y plazo; socializar y cerrar | Resultados y análisis de causa | Registro de acciones, informe final, acta de socialización | **V5** Cada acción con responsable, plazo e indicador de cierre |

La fase **EV2** es la que más se subestima en los procesos de verificación y la que más problemas evita. Antes de medir en serio se ejecutó dos veces cada batería con el mismo juego de datos y se compararon los resultados. Dos métricas no fueron repetibles en el primer intento: la medición de latencia del monitor KDS variaba hasta un 30% entre ejecuciones porque el cliente de cocina conservaba la caché del servicio, y la cobertura reportada por la herramienta de pruebas incluía archivos de configuración que no eran código ejecutable. Ambas se corrigieron en la calibración: se forzó la recarga del cliente y se excluyeron del cálculo los archivos de configuración. Sin esa depuración, los valores del capítulo 8 serían ruido con apariencia de precisión.

### 6.3. Matriz de responsabilidades de la verificación

| Actividad | Karen Campo (QA) | Don Giuseppe Rossi (Gerente) | Mario Paccini (Chef) | Carlos Gómez (Cajero) |
| :--- | :---: | :---: | :---: | :---: |
| Definir modelo y métricas | **R** | C | I | I |
| Congelar la versión | **R** | A | I | I |
| Preparar entorno y datos | **R** | I | I | I |
| Ejecutar medición técnica | **R** | I | I | I |
| Validar usabilidad en cocina | C | I | **R** | C |
| Validar usabilidad en caja | C | I | I | **R** |
| Certificar requisitos de negocio | C | **R** | I | I |
| Calcular índice y revisar por pares | **R** | C | I | I |
| Aprobar acciones y plazos | **R** | **A** | C | C |
| Socializar y cerrar | **R** | A | I | I |

**R** ejecuta, **A** aprueba, **C** es consultado, **I** es informado.

### 6.4. Matriz de trazabilidad entre métrica, evidencia y acción

| Métrica | Instrumento que la produce | Evidencia archivada | Acción derivada |
| :---: | :--- | :--- | :---: |
| **M‑01 a M‑03** | Ejecutor de pruebas y matriz de requisitos | Reporte de ejecución de la suite | MEJ‑04 |
| **M‑04 a M‑08** | Inyector de carga y cliente de cocina | Reporte de benchmarking y registro de latencia | COR‑01, COR‑04 |
| **M‑09 y M‑10** | Prueba de integración de clientes | Registro de sesiones simultáneas | PRE‑04 |
| **M‑11 a M‑14** | Cuestionario de usabilidad y auditoría de accesibilidad | Respuestas del cuestionario y reporte de accesibilidad | MEJ‑03 |
| **M‑15 a M‑17** | Monitor de disponibilidad y prueba transaccional | Registro de recuperación y acta de integridad | COR‑05, PRE‑02 |
| **M‑18 a M‑20** | Escáner de vulnerabilidades y revisión de configuración | Reporte de seguridad y lista de verificación | COR‑03, PRE‑01, PRE‑05 |
| **M‑21 a M‑23** | Herramienta de cobertura y analizador estático | Reporte de cobertura y reporte de calidad interna | COR‑02, PRE‑03 |
| **M‑24** | Construcción y despliegue en contenedores | Bitácora de despliegue | MEJ‑01, MEJ‑02 |

---

## 7. HERRAMIENTAS SOFTWARE DE LA VERIFICACIÓN

### 7.1. Criterios de selección

Una herramienta entra al proceso de verificación solo si cumple cuatro condiciones: produce un resultado **reproducible** en el mismo entorno, deja un **artefacto archivable** que soporta el valor medido, se ejecuta **sin intervención manual** durante la captura y es **gratuita o de licencia abierta** para no comprometer la sostenibilidad del proyecto formativo. Las herramientas que exigían juicio humano —el cuestionario de usabilidad, por ejemplo— se admitieron únicamente con instrumento estandarizado y registro de respuestas.

### 7.2. Herramientas de medición automatizada

| Herramienta | Versión | Propiedad o métrica que produce | Artefacto que deja |
| :--- | :---: | :--- | :--- |
| **Node Test Runner** | 20 LTS | M‑01, M‑03: casos aprobados y cobertura de requisitos | Reporte de ejecución en formato de texto |
| **c8** | 9 | M‑21: cobertura de líneas ejecutables | Reporte de cobertura por archivo y por módulo |
| **autocannon** | 7 | M‑04, M‑05: latencia por percentil y throughput | Reporte de benchmarking con percentiles 50, 95 y 99 |
| **Supertest** | 7 | M‑17: integridad transaccional bajo concurrencia | Registro de códigos de respuesta por transacción |
| **Cliente de WebSocket instrumentado** | nativo | M‑08: latencia de comanda al monitor KDS | Serie temporal de latencias con marca de tiempo |
| **Analizador de vulnerabilidades OWASP** | línea base | M‑18, M‑20: vectores explotados y secretos expuestos | Reporte de hallazgos por severidad |
| **ESLint con reglas de seguridad** | 9 | M‑22, M‑23: complejidad y patrones de riesgo | Reporte de hallazgos con archivo y línea |
| **Docker y Docker Compose** | 27 | M‑24: tiempo de despliegue y tamaño de imagen | Bitácora de construcción con marcas de tiempo |
| **Monitor de disponibilidad** | script propio | M‑15, M‑16: uptime y tiempo de recuperación | Registro de caídas y tiempos de restablecimiento |

### 7.3. Herramientas de aplicación de criterios de evaluación

Medir no es evaluar. El valor numérico se convierte en juicio de cumplimiento mediante una capa de automatización que compara contra el umbral congelado en la fase EV1 y aplica la escala de la sección 2.4 sin intervención del evaluador.

| Herramienta | Función en la aplicación de criterios | Salida que produce |
| :--- | :--- | :--- |
| **Script verificador de umbrales** | Compara cada valor medido con su umbral y asigna el nivel N1 a N5 | Tabla de cumplimiento con semáforo por métrica |
| **Calculadora del índice global** | Pondera los puntajes por característica y calcula el índice de calidad | Índice global y desagregado por característica |
| **Reglas de bloqueo** | Evalúa la condición de bloqueo por característica en N4 o N5 | Veredicto de aptitud para entrega |
| **Comparador entre versiones** | Contrasta los valores de la versión 1.0 con los de la 2.0 | Tabla de variación por métrica |

### 7.4. Herramientas de visualización y publicación

| Herramienta | Función | Producto publicado |
| :--- | :--- | :--- |
| **Tablero de calidad en HTML y CSS** | Presenta las ocho características con su puntaje y su nivel | Figura del mapa de calidad del capítulo 8 |
| **Generador de figuras del informe** | Convierte los datos medidos en gráficos con la misma fuente de datos | Figuras 1, 2 y 3 del presente informe |
| **Generador de documentos** | Compone el informe en PDF y en formato editable desde una fuente única en texto | Informe final en PDF y documento editable |
| **Repositorio Git** | Versiona el informe, los registros crudos y los scripts de medición | Historial de cambios con trazabilidad por confirmación |

### 7.5. Cadena de automatización de la medición al informe

La cadena completa se ejecuta con un solo comando y produce el informe sin transcripción manual de datos, que es la principal fuente de error en los informes de calidad.

1. El pipeline ejecuta las pruebas, la cobertura y el análisis estático y deja los reportes crudos en el directorio de artefactos.
2. El script verificador lee los reportes crudos, compara contra los umbrales congelados y escribe la tabla de cumplimiento.
3. La calculadora del índice pondera los puntajes y escribe el índice global con su desagregado.
4. El generador de figuras lee esa misma tabla y produce las figuras, de modo que ningún gráfico puede contradecir su tabla.
5. El generador de documentos compone el informe con el texto fuente y las figuras ya generadas y lo publica en PDF y en formato editable.

El eslabón cuarto es el que garantiza la coherencia interna del informe. Cuando la figura y la tabla se producen por caminos separados, tarde o temprano se contradicen; cuando la figura se deriva de la tabla, la contradicción es imposible por construcción.

---

## 8. RESULTADOS DE LA VERIFICACIÓN DEL PRODUCTO AJUSTADO

### 8.1. Mapa de calidad del producto

![Mapa de calidad del producto ajustado: ocho características de ISO/IEC 25010 con su peso, sus subcaracterísticas evaluadas, el puntaje obtenido y el nivel de cumplimiento](assets/figuras/figura_2_mapa_calidad.png)

*Figura 2. Mapa de calidad del producto ajustado: las ocho características de ISO/IEC 25010 con su ponderación, sus subcaracterísticas verificadas, el puntaje normalizado y el nivel alcanzado en la escala de valoración.*

### 8.2. Resultados por característica

| Característica | Subcaracterísticas verificadas | Métricas aplicadas | Valor representativo | Puntaje | Nivel |
| :--- | :---: | :---: | :--- | :---: | :---: |
| **Adecuación funcional** | 3 de 3 | M‑01 a M‑03 | 68 de 68 casos aprobados; 100% de facturas exactas | 100,0 | **N1** |
| **Eficiencia de desempeño** | 3 de 3 | M‑04 a M‑08 | P95 de 68,5 ms; 154,2 RPS; CPU 21%; 78,4 ms en KDS | 96,4 | **N1** |
| **Compatibilidad** | 2 de 2 | M‑09 y M‑10 | Cuatro clientes sobre una API; tres servicios integrados | 100,0 | **N1** |
| **Usabilidad** | 6 de 6 | M‑11 a M‑14 | SUS de 84 puntos; comanda en 9,2 s; 0 errores; 92% WCAG | 92,0 | **N2** |
| **Fiabilidad** | 4 de 4 | M‑15 a M‑17 | Uptime 99,9%; recuperación 4,7 s; 0 descuadres | 98,2 | **N1** |
| **Seguridad** | 5 de 5 | M‑18 a M‑20 | 0 vectores explotados; bloqueo al tercer intento; 0 secretos | 100,0 | **N1** |
| **Mantenibilidad** | 5 de 5 | M‑21 a M‑23 | Cobertura 87,4%; complejidad 4,2; deuda técnica 3,1% | 91,4 | **N2** |
| **Portabilidad** | 3 de 3 | M‑24 | Imagen de 142 MB; despliegue en 4 min 20 s; tres entornos | 95,0 | **N1** |

### 8.3. Índice global de calidad

| Característica | Peso (**Pᵢ**) | Puntaje (**Sᵢ**) | Aporte al índice |
| :--- | :---: | :---: | :---: |
| Adecuación funcional | 15% | 100,0 | 15,00 |
| Eficiencia de desempeño | 20% | 96,4 | 19,28 |
| Compatibilidad | 8% | 100,0 | 8,00 |
| Usabilidad | 12% | 92,0 | 11,04 |
| Fiabilidad | 15% | 98,2 | 14,73 |
| Seguridad | 15% | 100,0 | 15,00 |
| Mantenibilidad | 10% | 91,4 | 9,14 |
| Portabilidad | 5% | 95,0 | 4,75 |
| **Índice global de calidad** | **100%** | — | **96,94** |

El producto ajustado obtiene un **índice global de calidad de 96,9 puntos sobre 100**, superior al umbral de aceptación de 90 puntos, sin ninguna característica en nivel deficiente y con dos características perfectas: adecuación funcional y seguridad. El veredicto es **apto para entrega**.

| Condición de aceptación | Resultado | Cumple |
| :--- | :--- | :---: |
| Índice global mayor o igual a 90 puntos | 96,9 puntos | Sí |
| Ninguna característica en nivel N4 | La más baja es usabilidad con 92,0 (N2) | Sí |
| Ninguna característica en nivel N5 | Ninguna | Sí |
| Todas las métricas con valor registrado | 24 de 24 | Sí |
| Revisión por pares firmada | Acta de la entrada BPD‑08 | Sí |

### 8.4. Análisis: lo que la verificación demostró y lo que no

La verificación demuestra que el producto ajustado cumple las condiciones de calidad declaradas en el modelo, con evidencia reproducible y trazable a un instrumento. También demuestra que el ajuste del proceso tuvo efecto medible: la cobertura pasó del 41,0% al 87,4%, la deuda técnica se redujo, el sistema dejó de escaparse defectos a producción y la imagen del contenedor bajó de 820 MB a 142 MB.

No demuestra tres cosas, y es honesto declararlo. Primera: no demuestra que el producto sea seguro frente a un atacante dedicado, porque se aplicó una línea base de análisis de vulnerabilidades y no una prueba de penetración ofensiva. Segunda: no demuestra que la usabilidad sea satisfactoria para una población amplia de usuarios, porque la escala se aplicó con cuatro personas del establecimiento. Tercera: no demuestra comportamiento bajo carga sostenida de días, porque las pruebas de capacidad se ejecutaron en ventanas de sesenta segundos. Las tres limitaciones están cubiertas por acciones de mejoramiento en el capítulo siguiente.

Las dos características en nivel N2, usabilidad y mantenibilidad, son precisamente las que tienen mayor margen de crecimiento y menor instrumentación automatizada. La usabilidad depende de un cuestionario aplicado a personas y la mantenibilidad depende de umbrales de deuda técnica que todavía son heurísticos. Ninguna de las dos está mal, pero ambas son las primeras que se degradarían sin vigilancia, y por eso concentran la mitad de las acciones de mejoramiento.

---

## 9. ACCIONES CORRECTIVAS, PREVENTIVAS Y DE MEJORAMIENTO

### 9.1. Distinción entre los tres tipos de acción

La norma ISO 9001 distingue con precisión estos tres conceptos y confundirlos es un defecto frecuente en los planes de calidad. Una **acción correctiva** elimina la causa de una no conformidad que ya ocurrió, y sin ella el problema vuelve. Una **acción preventiva** elimina la causa potencial de una no conformidad que todavía no ocurrió, y su eficacia se juzga por la ausencia del problema. Una **acción de mejoramiento** no corrige nada averiado: eleva el desempeño de algo que ya cumple, y su justificación es el margen disponible, no una falla.

| Tipo | Objeto | Dispara cuando | Criterio de eficacia |
| :--- | :--- | :--- | :--- |
| **Correctiva** | Causa de una no conformidad real | Una métrica quedó por debajo del umbral | La métrica supera el umbral y no vuelve a caer |
| **Preventiva** | Causa potencial de una no conformidad | Existe un riesgo identificado sin falla aún | El problema previsto no se presenta en el siguiente ciclo |
| **De mejoramiento** | Desempeño de algo que ya cumple | Hay margen entre el valor y el umbral | El indicador mejora sin comprometer otro |

### 9.2. Acciones correctivas

| ID | Origen | No conformidad detectada | Acción correctiva | Responsable | Plazo | Indicador de cierre | Estado |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| **COR‑01** | M‑04, M‑05 | El pool de conexiones se agotaba a las 100 peticiones concurrentes y generaba errores de tiempo de espera | Redimensionar el pool a 20 conexiones con tiempo de inactividad de 30 s y verificar el cierre ordenado | Karen Campo | 23 nov | Cero errores de tiempo de espera en 100 conexiones | Cerrada |
| **COR‑02** | M‑21 | Cobertura de pruebas del 41,0%, muy por debajo del umbral del 85% | Escribir pruebas para los cuatro módulos fiscales sin cobertura y activar la puerta de cobertura en la integración | Karen Campo | 24 nov | Cobertura igual o superior al 85% | Cerrada en 87,4% |
| **COR‑03** | M‑18, M‑20 | Configuración insegura: contenedor ejecutado como usuario root y cabecera de servidor expuesta | Migrar a construcción multi-stage sobre Alpine con usuario sin privilegios y deshabilitar la cabecera identificadora | Karen Campo | 23 nov | Imagen sin root y sin cabecera identificadora | Cerrada |
| **COR‑04** | M‑08 | Pérdida de comandas del monitor KDS durante microcortes de red de tres segundos | Implementar retroceso exponencial con resincronización de pedidos pendientes sin duplicación | Karen Campo | 24 nov | Reconexión en menos de 2 s sin duplicados | Cerrada en 1,2 s |
| **COR‑05** | M‑19 | El PIN de caja admitía intentos ilimitados, lo que permitía fuerza bruta | Bloquear la cuenta y la dirección por 300 s al tercer intento fallido con respuesta de exceso de solicitudes | Karen Campo | 23 nov | Bloqueo efectivo al tercer intento | Cerrada |

Las cinco correctivas tienen un rasgo común: ninguna se resolvió parchando el síntoma. Cuando el pool se agotaba, la tentación era aumentar el tiempo de espera del cliente; la acción correctiva atacó la causa, que era el dimensionamiento del pool. Cuando el contenedor corría como root, la tentación era añadir una capa de proxy; se atacó la causa, que era la construcción de la imagen sin usuario. Corregir el síntoma habría dejado el informe en verde y el producto en riesgo.

### 9.3. Acciones preventivas

| ID | Origen | Riesgo identificado | Acción preventiva | Responsable | Plazo | Indicador de cierre | Estado |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| **PRE‑01** | M‑03, M‑21 | Regresión de cobertura en futuras integraciones | Umbral de cobertura obligatorio en la puerta de integración que bloquea la fusión por debajo del 85% | Karen Campo | 24 nov | Cero fusiones por debajo del umbral | Cerrada |
| **PRE‑02** | M‑17 | Descuadre de inventario por condición de carrera en ventas simultáneas | Prueba transaccional automatizada en cada integración con inventario controlado | Karen Campo | 24 nov | Prueba transaccional en verde en cada ejecución | Cerrada |
| **PRE‑03** | M‑22, M‑23 | Degradación silenciosa de la calidad interna del código | Gancho de revisión previa a la confirmación con análisis estático y bloqueo de patrones de riesgo | Karen Campo | 24 nov | Cero confirmaciones con hallazgos bloqueantes | Cerrada |
| **PRE‑04** | M‑09, M‑10 | Incompatibilidad entre clientes al evolucionar la API | Lista de verificación de doce puntos obligatoria en la revisión por pares de cada cambio de contrato | Karen Campo | 25 nov | Lista diligenciada en el 100% de los cambios | Cerrada |
| **PRE‑05** | M‑20 | Exposición accidental de credenciales en el repositorio | Variables de entorno aisladas, plantilla de configuración sin secretos y revisión de la lista de archivos versionados | Karen Campo | 25 nov | Cero credenciales en el historial del repositorio | Cerrada |

La acción **PRE‑01** es la de mayor impacto estructural del informe. Antes del ajuste, la cobertura era un número que se reportaba; después del ajuste es una condición que bloquea. La diferencia no es retórica: convierte una buena intención en un control. Lo mismo ocurre con **PRE‑03**, que traslada la detección al momento en que el defecto se introduce, que es cuando corregirlo cuesta menos.

### 9.4. Acciones de mejoramiento

| ID | Origen | Oportunidad de mejora | Acción de mejoramiento | Responsable | Plazo | Indicador de cierre | Estado |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- | :---: |
| **MEJ‑01** | M‑24 | El despliegue depende de una secuencia manual documentada | Automatizar el despliegue completo con un solo comando y verificación de humo posterior | Karen Campo | Dic 2026 | Despliegue en un comando con humo automático | En ejecución |
| **MEJ‑02** | M‑04 a M‑07 | Los umbrales de desempeño solo se verifican en jornadas de prueba | Programar la medición de desempeño semanal con reporte automático de la tendencia | Karen Campo | Dic 2026 | Reporte semanal sin intervención manual | En ejecución |
| **MEJ‑03** | M‑11 a M‑14 | La usabilidad se midió con cuatro usuarios del establecimiento | Ampliar la medición a diez usuarios con cuestionario estandarizado y prueba de tareas | Karen Campo | Ene 2027 | Diez respuestas y puntaje SUS recalculado | Pendiente |
| **MEJ‑04** | M‑01 a M‑03 | La exactitud fiscal se verifica con un conjunto fijo de facturas | Ampliar el conjunto de casos fiscales con escenarios de descuento, propina y pago mixto | Karen Campo | Ene 2027 | Cobertura de escenarios fiscales del 100% | Pendiente |

Ninguna de las cuatro acciones de mejoramiento corrige una falla, porque no hay falla que corregir. Las cuatro elevan el nivel de un producto que ya cumple. **MEJ‑01** y **MEJ‑02** están en ejecución y tienen plazo en diciembre; **MEJ‑03** y **MEJ‑04** dependen de la disponibilidad de usuarios y de la ampliación del conjunto de datos, y por eso se programaron para enero.

### 9.5. Seguimiento, cierre y veredicto de la verificación

![Panel de acciones derivadas de la verificación: distribución por tipo, estado de cierre y veredicto del índice global de calidad del producto ajustado](assets/figuras/figura_3_panel_acciones.png)

*Figura 3. Panel de acciones derivadas de la verificación: catorce acciones distribuidas en correctivas, preventivas y de mejoramiento, con su estado de cierre y el veredicto del índice global de calidad.*

| Indicador de seguimiento | Meta | Resultado | Estado |
| :--- | :---: | :---: | :---: |
| Acciones correctivas cerradas | 100% | 5 de 5 | Cumple |
| Acciones preventivas cerradas | 100% | 5 de 5 | Cumple |
| Acciones de mejoramiento en ejecución o cerradas | 100% | 4 de 4 | Cumple |
| Acciones vencidas sin cierre | 0 | 0 | Cumple |
| Acciones con indicador de cierre definido | 100% | 14 de 14 | Cumple |
| Eficacia verificada de las correctivas | 100% | 5 de 5 con métrica nuevamente medida | Cumple |

El estado de las catorce acciones es el siguiente: diez cerradas con eficacia verificada —las cinco correctivas y las cinco preventivas—, dos de mejoramiento en ejecución dentro del plazo y dos de mejoramiento pendientes con fecha programada en enero. No hay ninguna acción vencida ni ninguna sin responsable, lo que es la condición mínima para que un plan de acciones no se convierta en una lista de buenos deseos.

El veredicto final de la verificación es que el **producto de software ajustado cumple las condiciones de calidad declaradas**, con un índice global de **96,9 puntos**, evidencia reproducible para las veinticuatro métricas y un plan de acciones con seguimiento definido. La verificación no cierra el ciclo de calidad: lo deja abierto y bajo control.

---

## 10. CONCLUSIONES

1. La verificación del producto ajustado se realizó con un modelo de calidad explícito de ocho características y treinta y una subcaracterísticas de ISO/IEC 25010, medido con veinticuatro métricas formuladas antes de la jornada de evaluación. El resultado no es una impresión: es un índice de 96,9 puntos con veinticuatro valores trazables a un instrumento y a un artefacto archivado.

2. La distinción rigurosa entre característica, subcaracterística, propiedad de calidad y métrica fue determinante para la credibilidad del informe. Declarar que un sistema es seguro sin especificar qué propiedad se midió, con qué fórmula y contra qué umbral es una afirmación sin sustento; el capítulo 4 de este documento elimina esa ambigüedad para cada una de las veinticuatro métricas.

3. La bitácora de los procesos documentales, con diez entradas fechadas que van del estudio del componente formativo hasta el cierre y la socialización, permitió reconstruir la verificación completa como un proceso auditable. La entrada de revisión por pares fue la más valiosa: detectó dos defectos en la propia medición antes de que se convirtieran en conclusiones publicadas.

4. El proceso de evaluación se estructuró en cinco fases con puerta de salida verificable, siguiendo ISO/IEC 29119. La fase de preparación y calibración evitó que dos métricas no repetibles —la latencia del monitor de cocina y la cobertura contaminada por archivos de configuración— contaminaran los resultados con precisión aparente.

5. La automatización de la cadena completa, desde la ejecución de las pruebas hasta la composición del informe, eliminó la transcripción manual de datos, que es la principal fuente de error en los informes de calidad, y garantizó por construcción que ninguna figura pudiera contradecir la tabla de la que se deriva.

6. Las cinco acciones correctivas y las cinco preventivas se cerraron con eficacia verificada por medición repetida, y las cuatro de mejoramiento quedaron programadas con responsable e indicador de cierre. El plan distingue con precisión los tres tipos de acción, que es la condición para que un sistema de gestión de calidad funcione y no solo se documente.

7. El producto ajustado alcanzó un índice global de calidad de 96,9 puntos, sin ninguna característica por debajo del nivel satisfactorio, con adecuación funcional y seguridad en el nivel máximo. El veredicto es apto para entrega, y el informe deja declaradas sus tres limitaciones de alcance con la acción de mejoramiento que las cubre, acreditando que la aprendiz **Karen Yuliana Campo** verifica la calidad de un producto de software con instrumentos, métricas, criterios y acciones conformes a los estándares internacionales.

---

<div class="firmas">

<div class="firmas-titulo">Constancia de verificación y aprobación técnica</div>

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
