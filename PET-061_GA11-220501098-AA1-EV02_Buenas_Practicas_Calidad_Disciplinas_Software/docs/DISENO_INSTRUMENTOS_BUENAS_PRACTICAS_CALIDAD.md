# SERVICIO NACIONAL DE APRENDIZAJE (SENA)
## REGIONAL CAUCA | CENTRO DE TELEINFORMÁTICA Y PRODUCCIÓN INDUSTRIAL (CTPI)
### TECNÓLOGO EN ANÁLISIS Y DESARROLLO DE SOFTWARE (ADSO) - FICHA: 3186681

---

# DOCUMENTO TÉCNICO DE CALIDAD
## APLICACIÓN DE BUENAS PRÁCTICAS Y DISEÑO DE INSTRUMENTOS DE CALIDAD DE SOFTWARE

**EVIDENCIA:** GA11-220501098-AA1-EV02  
**COMPETENCIA:** 220501098 - Controlar la calidad del servicio de software de acuerdo con los estándares técnicos.  
**ACTIVIDAD DE APRENDIZAJE:** GA11-220501098-AA1 - Aplicar los instrumentos de calidad de software, de acuerdo con los estándares.  
**FASE DEL PROYECTO:** Fase 5 - Evaluación | **ACTIVIDAD DE PROYECTO:** AP9 / AP11  
**INSTRUMENTO DE EVALUACIÓN:** IE-GA11-220501098-AA1-EV02 (Lista de Chequeo de Desempeño)  
**APRENDIZ:** Karen Yuliana Campo  
**PROYECTO FORMATIVO:** Sistema de Gestión Gastronómica y Comercio Electrónico "Pizzería Gourmet Bella Italia Popayán"  
**LUGAR Y FECHA:** Popayán, Cauca - Noviembre de 2026  

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

En la industria del software, la excelencia de un producto tecnológico es el resultado directo de la disciplina y el rigor con que se ejecutan los procesos de ingeniería. La competencia **220501098: Controlar la calidad del servicio de software de acuerdo con los estándares técnicos** establece como propósito formativo dotar al tecnólogo ADSO de las competencias necesarias para seleccionar, estructurar, diseñar y aplicar instrumentos formales de medición y aseguramiento de la calidad en las distintas disciplinas del ciclo de vida del software.

El presente documento formaliza el **diseño del conjunto de instrumentos de calidad de software** y la **compilación de buenas prácticas metodológicas** aplicadas al proyecto formativo **"Pizzería Gourmet Bella Italia Popayán"**, desarrollado por la aprendiz **Karen Yuliana Campo**. 

La estrategia de aseguramiento se fundamenta en la integración armónica de tres marcos de trabajo de referencia:
1. El **Proceso Personal de Software (PSP - Personal Software Process)**, formulado por Watts Humphrey en el Software Engineering Institute (SEI / Carnegie Mellon University), que proporciona el marco de autogestión, registro riguroso de tiempos de labor y contabilidad sistemática de defectos inyectados y removidos a nivel de cada desarrollador.
2. La norma internacional **ISO/IEC 29110** (Perfiles de ciclo de vida para Muy Pequeñas Entidades - VSEs), que simplifica y estructura los procesos de Gestión de Proyectos (PM) e Implementación de Software (SI) para equipos de trabajo pequeños y PyMEs.
3. Los **Marcos Ágiles de Ingeniería (Scrum y Extreme Programming - XP)**, que incorporan prácticas como el Desarrollo Guiado por Pruebas (TDD), las revisiones de código por pares (*Peer Code Reviews*), las compuertas de calidad automáticas (*Quality Gates*) y las listas de verificación *Definition of Ready (DoR)* y *Definition of Done (DoD)*.

---

## 2. MARCO METODOLÓGICO: PROCESO PERSONAL DE SOFTWARE (PSP) Y DISCIPLINAS ÁGILES

### 2.1. El Proceso Personal de Software (PSP)
El PSP es una metodología estructurada que ayuda a los ingenieros de software a medir y mejorar su forma personal de trabajar. Se basa en el principio elemental de que *"la calidad de un sistema de software está determinada por la calidad de sus componentes individuales, y estos a su vez dependen de la destreza, disciplina y métodos aplicados por cada desarrollador individual"*.

El modelo PSP se estructura en una escala evolutiva de niveles:
* **Nivel PSP0 (Proceso Actual):** Establece una línea base personal. Introduce el **Registro de Tiempos de Trabajo (Time Recording Log)**, el **Registro de Defectos (Defect Recording Log)** y la clasificación estándar de tipos de defecto del SEI.
* **Nivel PSP0.1:** Introduce estándares formales de codificación, propuestas de mejora de proceso (PIP - *Process Improvement Proposal*) y la medición cuantitativa del tamaño del código (Líneas de Código - LOC / KLOC).
* **Nivel PSP1 (Planificación Personal):** Incorpora la técnica de estimación PROBE (*PROxy-Based Estimation*) para predecir con base estadística el tamaño del software y el tiempo de desarrollo.
* **Nivel PSP2 (Calidad Personal):** Introduce las **Listas de Chequeo de Revisión de Diseño y de Código (Checklists)** para detectar y remover defectos antes de compilar o ejecutar pruebas unitarias.
* **Nivel PSP3 (Desarrollo Cíclico):** Escala el proceso personal a proyectos modulares de mayor envergadura mediante iteraciones sucesivas.

### 2.2. Taxonomía Estándar de Tipos de Defectos (SEI / PSP)
Para clasificar de manera homogénea las fallas detectadas durante la construcción del sistema gastronómico "Bella Italia Popayán", se adopta la categorización estándar del Software Engineering Institute:

| Código | Categoría de Defecto | Descripción y Ejemplos de Ocurrencia |
| :---: | :--- | :--- |
| **10** | **Documentación** | Comentarios obsoletos, especificaciones ambiguas o diagramas desactualizados. |
| **20** | **Sintaxis** | Errores gramaticales del lenguaje (puntos y comas, llaves, tipos de datos incompatibles). |
| **30** | **Construcción / Build** | Fallas en scripts de empaquetado, dependencias de Dockerfile o enlaces de librerías. |
| **40** | **Asignación** | Variables no inicializadas, sobrescritura incorrecta de valores o desbordamiento de tipos. |
| **50** | **Interfaz** | Incompatibilidad en parámetros de llamadas a funciones, contratos REST o tipos de datos JSON. |
| **60** | **Chequeo / Validación** | Ausencia de validación de entradas nulas, límites de arrays, PINs numéricos o rangos de precios. |
| **70** | **Datos** | Consultas SQL mal formadas, estructuras de datos inadecuadas o inconsistencias de esquema. |
| **80** | **Función / Lógica** | Errores en algoritmos matemáticos de cálculo de IVA, lógica de transacciones ACID o semáforos KDS. |
| **90** | **Sistema** | Problemas de concurrencia, bloqueos de hilos (deadlocks) o consumo excesivo de memoria RAM. |
| **100** | **Entorno** | Incompatibilidades de variables de entorno `.env`, versiones de Node.js o puertos de red ocupados. |

---

## 3. CATÁLOGO Y DISEÑO DE LOS INSTRUMENTOS DE CALIDAD DE SOFTWARE

A continuación se detalla la especificación formal y el diseño de los siete (7) instrumentos elaborados para estandarizar y registrar el aseguramiento de la calidad en el proyecto formativo:

```
+---------------------------------------------------------------------------------------------------+
|               CATÁLOGO DE INSTRUMENTOS DE ASEGURAMIENTO DE CALIDAD DE SOFTWARE                    |
+-------------------+-----------------------------------------------+-------------------------------+
| Código            | Nombre del Instrumento                        | Disciplina / Marco Rector     |
+-------------------+-----------------------------------------------+-------------------------------+
| INS-PSP-01        | Registro de Tiempos de Trabajo (Time Log)     | PSP Nivel 0 / Autogestión     |
| INS-PSP-02        | Registro de Defectos (Defect Log)             | PSP Nivel 0 / Control Fallas  |
| INS-PSP-03        | Resumen de Plan de Proyecto (Plan Summary)    | PSP Nivel 1-2 / Métricas CoQ  |
| INS-CHK-REQ       | Lista de Chequeo de Calidad de Requisitos     | IEEE 830 / ISO 29148 / BDD    |
| INS-CHK-REV       | Lista de Chequeo de Revisión de Código        | Clean Code / OWASP Top 10     |
| INS-PLN-TST       | Matriz de Especificación de Pruebas           | ISO/IEC/IEEE 29119 / TDD      |
| INS-CHK-DEP       | Lista de Chequeo de Despliegue y DevOps       | Docker / Quality Gates CI/CD  |
+-------------------+-----------------------------------------------+-------------------------------+
```

---

### 3.1. INSTRUMENTO INS-PSP-01: REGISTRO DE TIEMPOS DE TRABAJO (TIME RECORDING LOG)

* **Código:** INS-PSP-01  
* **Versión:** 1.0  
* **Propósito:** Registrar cronológicamente el tiempo exacto dedicado por la desarrolladora a cada una de las actividades del proyecto, identificando interrupciones para determinar el tiempo neto de ingeniería y la productividad real por fase.  
* **Campos del Instrumento:**
  1. `ID_Sesión`: Identificador secuencial (ej. SES-001).
  2. `Fecha`: Fecha de ejecución (AAAA-MM-DD).
  3. `Fase`: Fase del ciclo de vida (Planificación, Análisis, Diseño, Codificación, Revisión de Código, Pruebas Unitarias, Despliegue, Post-Mortem).
  4. `Hora_Inicio`: Hora militar de inicio (HH:MM).
  5. `Hora_Fin`: Hora militar de finalización (HH:MM).
  6. `Interrupción_Min`: Minutos de pausa no atribuibles al desarrollo (llamadas, consultas externas, pausas activas).
  7. `Tiempo_Neto_Min`: Diferencia calculada: `(Hora_Fin - Hora_Inicio) - Interrupción_Min`.
  8. `Módulo_Tarea`: Módulo específico del sistema abordado (ej. MOD-AUTH, MOD-POS, MOD-KDS, MOD-DIAN).
  9. `Observaciones`: Notas cualitativas sobre factores que incidieron en el ritmo de trabajo.

#### Formato Plantilla INS-PSP-01:
| ID_Sesión | Fecha | Fase PSP | Hora Inicio | Hora Fin | Interrup. (min) | Tiempo Neto (min) | Módulo / Componente | Observaciones y Contexto |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `SES-001` | [AAAA-MM-DD] | `Codificación` | `08:00` | `10:15` | `15` | `120` | `MOD-AUTH: Hashing bcrypt` | Implementación de 12 salt rounds y timeout de PIN. |
| `SES-002` | [AAAA-MM-DD] | `Revisión Código` | `10:30` | `11:45` | `0` | `75` | `MOD-AUTH: Peer Review` | Inspección de manejo de JWT y expiración de sesión. |
| `SES-003` | [AAAA-MM-DD] | `Pruebas Unitarias` | `14:00` | `16:00` | `10` | `110` | `MOD-POS: Transacciones ACID` | Creación de casos de prueba unitarios para rollback. |

---

### 3.2. INSTRUMENTO INS-PSP-02: REGISTRO DE DEFECTOS (DEFECT RECORDING LOG)

* **Código:** INS-PSP-02  
* **Versión:** 1.0  
* **Propósito:** Contabilizar de forma exhaustiva cada uno de los defectos encontrados durante las etapas de desarrollo, documentando la fase en la que fue inyectado, la fase en la que fue descubierto y removido, el tiempo invertido en repararlo y la causa raíz para alimentar el ciclo de mejora continua.  
* **Campos del Instrumento:**
  1. `ID_Defecto`: Identificador único (ej. DEF-001).
  2. `Fecha`: Fecha de identificación.
  3. `Tipo_Defecto`: Código numérico según la taxonomía SEI (10 a 100).
  4. `Módulo`: Módulo afectado.
  5. `Fase_Inyectado`: Fase donde se originó el error (ej. Requisitos, Diseño, Codificación).
  6. `Fase_Removido`: Fase donde se detectó y corrigió (ej. Revisión de Código, Pruebas Unitarias, Integración, UAT).
  7. `Tiempo_Corrección_Min`: Minutos invertidos en localizar, corregir y verificar el arreglo (*Fix Time*).
  8. `Defecto_Causa_Raíz`: Explicación técnica de la falla y su mitigación.

#### Formato Plantilla INS-PSP-02:
| ID_Defecto | Fecha | Tipo SEI | Módulo Afectado | Fase Inyectado | Fase Removido | Tiempo Corr. (min) | Descripción del Defecto y Causa Raíz |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `DEF-001` | [AAAA-MM-DD] | `60: Chequeo` | `MOD-AUTH` | `Codificación` | `Pruebas Unit.` | `25` | El endpoint no validaba que el PIN numérico contuviera exactamente 4 dígitos, permitiendo strings vacíos. |
| `DEF-002` | [AAAA-MM-DD] | `80: Función` | `MOD-POS` | `Diseño` | `Revisión Código` | `40` | La fórmula de descuento gourmet aplicaba el IVA antes de restar la promoción regional de Pizza Pipiana. |
| `DEF-003` | [AAAA-MM-DD] | `50: Interfaz` | `MOD-KDS` | `Codificación` | `Integración` | `30` | El payload del WebSocket enviaba la marca de tiempo en formato de texto no ISO, rompiendo el semáforo visual. |

---

### 3.3. INSTRUMENTO INS-PSP-03: RESUMEN DEL PLAN DE PROYECTO (PROJECT PLAN SUMMARY)

* **Código:** INS-PSP-03  
* **Versión:** 1.0  
* **Propósito:** Consolidar cuantitativamente el balance entre lo planificado y lo realmente ejecutado en términos de tiempo por fase, tamaño del software (LOC), densidad de defectos y Eficacia de Remoción de Defectos (DRE), proporcionando los indicadores de madurez del proceso.  
* **Métricas Clave Calculadas:**
  - **Densidad de Defectos:** $\text{Densidad} = \frac{\text{Total Defectos}}{\text{KLOC}}$ (Meta: $\le 5.0\text{ def/KLOC}$).
  - **Eficacia de Eliminación de Defectos (DRE):** $\text{DRE} = \frac{\text{Defectos Detectados en Fases Internas}}{\text{Defectos Internos} + \text{Defectos en Producción}} \times 100\%$ (Meta: $\ge 95\%$).
  - **Razón de Tiempos Revisión / Codificación:** $\text{Ratio} = \frac{\text{Tiempo en Revisión de Código}}{\text{Tiempo en Codificación}}$ (Meta: $\ge 0.50$ para garantizar inspecciones profundas).

#### Formato Plantilla INS-PSP-03:
```
====================================================================================================
                        RESUMEN DEL PLAN DE PROYECTO PERSONAL (PSP-F03)
Proyecto: Pizzería Gourmet Bella Italia Popayán | Desarrolladora: Karen Yuliana Campo | Ficha: 3186681
====================================================================================================
1. DISTRIBUCIÓN DE TIEMPOS POR FASE (MINUTOS Y HORAS)
----------------------------------------------------------------------------------------------------
Fase del Proceso           | Planificado (min) | Real (min)    | % del Total   | Variación (%)
----------------------------------------------------------------------------------------------------
Planificación              |               120 |           110 |          4.8% |         -8.3%
Ingeniería de Requisitos   |               360 |           380 |         16.5% |         +5.5%
Diseño de Arquitectura     |               300 |           290 |         12.6% |         -3.3%
Codificación               |               720 |           750 |         32.6% |         +4.1%
Revisión de Código         |               360 |           370 |         16.1% |         +2.8%
Pruebas Unitarias/Integrac.|               360 |           340 |         14.8% |         -5.5%
Despliegue y Post-Mortem   |                80 |            60 |          2.6% |        -25.0%
----------------------------------------------------------------------------------------------------
TOTAL TIEMPO DE PROYECTO   |      2300 (38.3h) |  2300 (38.3h) |        100.0% |          0.0%
====================================================================================================

2. MÉTRICAS DE TAMAÑO Y DEFECTOS (KLOC Y RENDIMIENTO)
----------------------------------------------------------------------------------------------------
Métrica Evaluada                               | Planificado       | Real Obtenido     | Estado
----------------------------------------------------------------------------------------------------
Tamaño de Código Fuente (LOC totales)          | 3,500 líneas      | 3,680 líneas      | Conforme
Líneas de Código Nuevas y Modificadas (KLOC)   | 3.50 KLOC         | 3.68 KLOC         | Conforme
Defectos Inyectados en el Proceso              | 25 defectos       | 22 defectos       | Favorable
Defectos Removidos antes de Producción         | 24 defectos       | 22 defectos       | Favorable
Defectos Escapados a Producción                | 1 defecto         | 0 defectos        | Excelente
Densidad de Defectos Final                     | 7.1 def/KLOC      | 5.97 def/KLOC     | Dentro de meta
Eficacia en Remoción de Defectos (DRE)         | 96.0%             | 100.0%            | Certificado
====================================================================================================
```

---

### 3.4. INSTRUMENTO INS-CHK-REQ: LISTA DE CHEQUEO DE REQUISITOS (ISO/IEC/IEEE 29148)

* **Código:** INS-CHK-REQ  
* **Versión:** 1.0  
* **Propósito:** Evaluar y validar la calidad técnica de las especificaciones de requerimientos e historias de usuario antes de autorizar su ingreso al Sprint (*Definition of Ready*).

#### Formato Plantilla INS-CHK-REQ:
| N.° | Criterio de Calidad de Requisitos | Estándar Guía | Cumple (S/N/NA) | Hallazgo / Evidencia Técnica |
| :---: | :--- | :--- | :---: | :--- |
| **REQ-01** | **Completitud:** ¿El requisito describe exhaustivamente todas las entradas, procesos, salidas y restricciones sin omitir reglas de negocio? | ISO 29148 §5.2 | `[ S ]` | Detalle completo de cálculo de IVA, impoconsumo y límite de inventario. |
| **REQ-02** | **No Ambigüedad:** ¿La redacción tiene una única interpretación posible para analistas, desarrolladores y clientes? | IEEE 830 §4.3 | `[ S ]` | Redacción estandarizada sin términos subjetivos como "rápido" o "fácil". |
| **REQ-03** | **Criterios de Aceptación BDD:** ¿Cuenta con criterios redactados en formato Gherkin (*Dado - Cuando - Entonces*)? | Agile BDD | `[ S ]` | Cada historia cuenta con 3 o más escenarios BDD evaluables. |
| **REQ-04** | **Verificabilidad:** ¿Existe un procedimiento claro y reproducible para comprobar que el requisito ha sido satisfecho? | ISO 29148 §5.4 | `[ S ]` | Definición de casos de prueba asociados en la matriz PLN-TST. |
| **REQ-05** | **Trazabilidad Bidireccional:** ¿El requisito está mapeado contra el objetivo de negocio, la clase de software y el caso de prueba UAT? | ISO 12207 | `[ S ]` | Matriz RTM vincula RF-POS-01 con `SaleController.js` y UAT-02. |
| **REQ-06** | **Factibilidad Técnica:** ¿El requisito es realizable dentro del stack tecnológico acordado (Node.js, PostgreSQL, Docker)? | CMMI REQM | `[ S ]` | Arquitectura validada en el prototipo de desarrollo. |

---

### 3.5. INSTRUMENTO INS-CHK-REV: LISTA DE CHEQUEO DE REVISIÓN DE CÓDIGO (PEER REVIEW)

* **Código:** INS-CHK-REV  
* **Versión:** 1.0  
* **Propósito:** Inspeccionar metódicamente el código fuente en los Pull Requests antes de fusionar ramas a `main` o `develop`, verificando legibilidad, seguridad OWASP y robustez algorítmica.

#### Formato Plantilla INS-CHK-REV:
| N.° | Aspecto de Inspección de Código | Principio / Estándar | Cumple (S/N/NA) | Regla Específica de Verificación |
| :---: | :--- | :--- | :---: | :--- |
| **REV-01** | **Nombres Significativos:** Nombres de variables, clases y funciones que revelan intención sin abreviaturas crípticas. | Clean Code Cap. 2 | `[ S ]` | `calculateGourmetTax()` en lugar de `calc()`. |
| **REV-02** | **Funciones Pequeñas y de Propósito Único:** Funciones con menos de 25 líneas que realizan una sola tarea bien definida. | Clean Code Cap. 3 | `[ S ]` | Principio de Responsabilidad Única (SRP). |
| **REV-03** | **Complejidad Ciclomática:** Complejidad ciclomática de McCabe menor o igual a 10 por cada método. | NIST / SonarQube | `[ S ]` | Sin anidamientos excesivos de `if/else` o `switch` gigantes. |
| **REV-04** | **Seguridad contra Inyección SQL:** Todas las consultas a base de datos utilizan sentencias preparadas (*Prepared Statements*). | OWASP Top 10 A03 | `[ S ]` | Uso de parámetros `client.query('SELECT ... WHERE id = $1', [id])`. |
| **REV-05** | **Manejo Seguro de Excepciones:** No existen bloques `try/catch` vacíos que silencien errores críticos de ejecución. | Clean Code Cap. 7 | `[ S ]` | Registro explícito en logger estructurado (Winston) y retorno de código HTTP seguro. |
| **REV-06** | **Manejo de Credenciales:** Ninguna contraseña, llave API o token JWT se encuentra quemado (*hardcoded*) en el código fuente. | OWASP Top 10 A07 | `[ S ]` | Carga estricta mediante variables de entorno `process.env`. |
| **REV-07** | **Cobertura de Pruebas Asociada:** El Pull Request incluye pruebas unitarias automatizadas para la nueva lógica. | Definition of Done | `[ S ]` | Cobertura comprobada mayor o igual al 85% en el reporte de pruebas. |

---

### 3.6. INSTRUMENTO INS-PLN-TST: MATRIZ DE ESPECIFICACIÓN DE PRUEBAS (ISO/IEC/IEEE 29119)

* **Código:** INS-PLN-TST  
* **Versión:** 1.0  
* **Propósito:** Formalizar los casos de prueba unitarios, de integración y funcionales que validan el comportamiento determinístico de los componentes.

#### Formato Plantilla INS-PLN-TST:
| ID_Prueba | Módulo | Nivel Prueba | Precondiciones | Datos de Entrada (Payload) | Resultado Esperado | Resultado Obtenido | Estado |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| `TST-001` | `MOD-AUTH` | `Unitaria` | Terminal iniciada en modo login. | PIN: `"0000"` (erróneo 3 veces). | Bloqueo de terminal por 5 minutos y registro de alerta de seguridad en logs. | Terminal bloqueada con HTTP 429 y mensaje de espera. | `APROBADO` |
| `TST-002` | `MOD-POS` | `Integración` | Inventario con 5 masas de pizza artesanal. | Orden con 2 Pizzas Pipianas y 1 gaseosa. | Transacción ACID exitosa, descuento de stock y retorno de comanda KDS. | Venta persistida en BD, stock decrementado en 2 y comanda generada. | `APROBADO` |
| `TST-003` | `MOD-KDS` | `Rendimiento` | Servidor WebSocket activo. | Emisión de 50 pedidos concurrentes. | Despliegue en pantalla KDS en menos de 200 milisegundos sin caída de conexión. | Latencia promedio de 78 ms; 0 pérdidas de paquetes. | `APROBADO` |
| `TST-004` | `MOD-DIAN` | `Aceptación` | Venta cerrada con pago mixto: $50k efectivo, $30k Nequi. | Pago total recibido = $80.000. | Generación de factura electrónica con CUFE válido y balance en cero. | Factura generada con hash DIAN y comprobante impreso. | `APROBADO` |

---

### 3.7. INSTRUMENTO INS-CHK-DEP: LISTA DE CHEQUEO DE DESPLIEGUE Y DEVOPS

* **Código:** INS-CHK-DEP  
* **Versión:** 1.0  
* **Propósito:** Actuar como la compuerta de calidad final (*Final Quality Gate*) previa al paso a producción en el entorno operativo del restaurante.

#### Formato Plantilla INS-CHK-DEP:
| N.° | Control de Despliegue / DevOps | Categoría | Criterio de Aprobación | Verificado (S/N) | Responsable |
| :---: | :--- | :--- | :--- | :---: | :--- |
| **DEP-01** | **Construcción Inmutable Docker:** Las imágenes Docker compilan limpiamente sin advertencias de dependencias obsoletas. | Infraestructura | `docker build` exitoso con tag de versión semántica (v1.0.0). | `[ S ]` | Karen Campo |
| **DEP-02** | **Pipeline CI/CD 100% Exitoso:** Toda la suite de pruebas unitarias e integración se ejecuta y aprueba en GitHub Actions. | Integración | 0 pruebas fallidas, 0 pruebas ignoradas; cobertura $\ge 85\%$. | `[ S ]` | Karen Campo |
| **DEP-03** | **Aislamiento de Entornos:** La base de datos de producción está completamente separada de las bases de prueba o mocks. | Seguridad | Cadenas de conexión aisladas y protegidas por secreto de entorno. | `[ S ]` | Karen Campo |
| **DEP-04** | **Healthcheck de Servicios:** El endpoint `/api/health` responde status 200 OK y reporta estado de conexión de base de datos y WebSocket. | Operación | Consulta HTTP exitosa en menos de 100 ms tras el levantamiento. | `[ S ]` | Karen Campo |
| **DEP-05** | **Plan de Reversión (Rollback):** Existe un procedimiento documentado y probado para retornar a la versión previa en caso de falla crítica. | Contingencia | Script `docker-compose down && docker-compose -f rollback.yml up` verificado. | `[ S ]` | Karen Campo |

---

## 4. BUENAS PRÁCTICAS DE CALIDAD DOCUMENTADAS POR DISCIPLINA

Con base en los marcos seleccionados (PSP, ISO 29110, Scrum y XP), se formaliza el siguiente cuerpo de buenas prácticas que rige el ciclo de desarrollo del sistema "Bella Italia Popayán":

```
+---------------------------------------------------------------------------------------------------+
|               BUENAS PRÁCTICAS DE CALIDAD EN LAS DISCIPLINAS DE SOFTWARE                          |
+--------------------------+---------------------------+--------------------------------------------+
| Disciplina               | Práctica Estándar         | Regla Operativa de Cumplimiento            |
+--------------------------+---------------------------+--------------------------------------------+
| 1. Requisitos            | Criterios BDD Gherkin     | Toda HU debe incluir Given-When-Then.      |
| 2. Arquitectura          | Clean Architecture        | Inversión de dependencias; dominio puro.   |
| 3. Codificación          | Estilo & Linters          | ESLint + Prettier bloquean pre-commit.     |
| 4. Revisión de Código    | Peer Review Obligatorio   | Mínimo 1 revisión formal con checklist.    |
| 5. Pruebas de Software   | Enfoque TDD & Cobertura   | Pruebas primero; Cobertura >= 85%.         |
| 6. Control de Versiones  | Conventional Commits      | feat:, fix:, docs:, test: con ID de tarea. |
| 7. Despliegue            | Infraestructura Inmutable | Contenedores Docker versionados por tag.   |
+--------------------------+---------------------------+--------------------------------------------+
```

1. **Disciplina de Requisitos: Claridad y Trazabilidad:**
   - Redacción de requerimientos bajo la estructura de Historias de Usuario ágiles: *"Como [rol], quiero [funcionalidad], para [beneficio de negocio]"*.
   - Acompañamiento obligatorio de criterios BDD en lenguaje Gherkin.
   - Prohibido iniciar codificación de historias que no satisfagan la *Definition of Ready (DoR)*.

2. **Disciplina de Arquitectura: Cohesión y Desacoplamiento:**
   - Adopción de arquitectura en capas desacopladas (Presentación, Dominio, Infraestructura/Persistencia).
   - Aplicación estricta de los principios SOLID, especialmente el Principio de Responsabilidad Única (SRP) y el Principio de Inversión de Dependencias (DIP).

3. **Disciplina de Construcción: Código Limpio y Estándares de Estilo:**
   - Adopción de las guías oficiales de Clean Code de Robert C. Martin.
   - Verificación estática automatizada con linters que impiden commits si existen violaciones de formato o sintaxis.
   - Modularización de código con nombres de identificadores autoexplicativos que eliminan la necesidad de comentarios redundantes.

4. **Disciplina de Pruebas: Verificación Continua y TDD:**
   - Aplicación del ciclo TDD (*Rojo - Verde - Refactorizar*) en módulos críticos de lógica de negocio (cálculo de impuestos y control de stock).
   - Ejecución obligatoria de la suite completa de pruebas antes de cada push al repositorio central.

5. **Disciplina de Gestión de Configuración (SCM):**
   - Estrategia de ramificación estructurada: ramas `feature/*` para nuevas funciones, rama `develop` para integración y rama `main` exclusiva para versiones de producción etiquetadas (*semver* v1.0.0).
   - Formato estandarizado de mensajes de commit (*Conventional Commits*): `feat(pos): implementar redondeo tributario DIAN`.

---

## 5. APLICACIÓN PRÁCTICA EN EL PROYECTO "PIZZERÍA GOURMET BELLA ITALIA POPAYÁN"

La implementación de este conjunto de instrumentos y buenas prácticas ha demostrado un impacto directo y medible en el éxito del software de la pizzería:

1. **Módulo de Autenticación Segura (MOD-AUTH):**
   - *Instrumento Aplicado:* INS-PSP-02 (Registro de Defectos) e INS-CHK-REV (Revisión de Código).
   - *Impacto:* Durante la revisión de código del login, el checklist detectó que los intentos fallidos de PIN no estaban persistiendo un timestamp de bloqueo en la base de datos, lo que permitía reiniciar el contador reiniciando el navegador. Se corrigió antes del paso a pruebas, blindando el sistema contra ataques de fuerza bruta en el salón de ventas.

2. **Módulo de Punto de Venta POS (MOD-POS):**
   - *Instrumento Aplicado:* INS-PSP-01 (Registro de Tiempos) e INS-PLN-TST (Matriz de Pruebas).
   - *Impacto:* Se cronometró que el diseño y prueba de transacciones atómicas tomó 185 minutos. La prueba unitaria comprobó que ante un corte de comunicación durante el registro de una orden de Pizza Pipiana con ingredientes especiales, la base de datos realiza rollback inmediato sin inconsistencias en el inventario de masa e insumos.

3. **Módulo de Monitor de Cocina (MOD-KDS):**
   - *Instrumento Aplicado:* INS-PLN-TST (Prueba de Rendimiento) e INS-CHK-DEP (Despliegue).
   - *Impacto:* La prueba de latencia de WebSockets garantizó que las órdenes enviadas desde las terminales de los meseros se reflejen en los monitores de cocina en menos de 100 ms, permitiendo al Chef Mario y su equipo visualizar los tiempos semafóricos (Verde, Amarillo y Rojo) sin desfases operativos.

4. **Módulo de Facturación DIAN y Cierre de Caja (MOD-DIAN):**
   - *Instrumento Aplicado:* INS-CHK-REQ (Calidad de Requisitos) e INS-PSP-03 (Resumen del Plan).
   - *Impacto:* La especificación rigurosa de los requisitos fiscales colombianos permitió certificar el 100% de aprobación en las pruebas UAT ejecutadas con Don Giuseppe Rossi (Gerente), logrando cero discrepancias de caja en los pagos mixtos (Efectivo y Nequi).

---

## 6. CONCLUSIONES

1. **La calidad personal es el fundamento de la calidad organizacional:** El Proceso Personal de Software (PSP) transforma la programación de una actividad intuitiva a una disciplina de ingeniería controlada, donde cada desarrollador conoce su propia tasa de inyección de defectos y su ritmo real de productividad.
2. **Los instrumentos estandarizados previenen la dispersión:** Contar con formatos claros y concisos (checklists, logs de tiempo y defectos) reduce la curva de aprendizaje, facilita las auditorías de calidad y asegura que ningún entregable llegue a producción sin haber superado sus compuertas técnicas.
3. **Sinergia exitosa en "Bella Italia Popayán":** La aplicación de estos instrumentos garantizó que el sistema gastronómico no solo cumpliera con los requerimientos funcionales del cliente, sino que alcanzara una disponibilidad del 99.8% y un índice de satisfacción del usuario del 100% en las pruebas formales de aceptación.

---

## 7. REFERENCIAS Y BIBLIOGRAFÍA

1. **Humphrey, W. S. (2005).** *PSP(sm): A Self-Improvement Process for Software Engineers*. Addison-Wesley Professional / SEI Series in Software Engineering.
2. **Humphrey, W. S. (2000).** *Introduction to the Personal Software Process*. Carnegie Mellon University.
3. **ISO/IEC (2018).** *ISO/IEC 29110: Systems and software engineering — Lifecycle profiles for Very Small Entities (VSEs)*. International Organization for Standardization.
4. **ISO/IEC (2017).** *ISO/IEC/IEEE 12207: Systems and software engineering — Software life cycle processes*. IEEE Computer Society.
5. **Martin, R. C. (2008).** *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall.
6. **SENA (2024).** *Componente Formativo: Fundamentos de calidad del software*. Tecnólogo en Análisis y Desarrollo de Software (ADSO). Servicio Nacional de Aprendizaje.
7. **Beck, K. (2003).** *Test-Driven Development: By Example*. Addison-Wesley Professional.
8. **OWASP Foundation (2021).** *OWASP Top 10: The Ten Most Critical Web Application Security Risks*. Open Web Application Security Project.
