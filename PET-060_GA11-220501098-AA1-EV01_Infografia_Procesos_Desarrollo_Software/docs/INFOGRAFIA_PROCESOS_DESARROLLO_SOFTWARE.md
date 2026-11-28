# SERVICIO NACIONAL DE APRENDIZAJE (SENA)
## REGIONAL CAUCA | CENTRO DE TELEINFORMÁTICA Y PRODUCCIÓN INDUSTRIAL (CTPI)
### TECNÓLOGO EN ANÁLISIS Y DESARROLLO DE SOFTWARE (ADSO) - FICHA: 3186681

---

# INFORME TÉCNICO Y CARACTERIZACIÓN DE PROCESOS
## INFOGRAFÍA: PROCESOS DE DESARROLLO DEL SOFTWARE Y LINEAMIENTOS DE CALIDAD

**EVIDENCIA:** GA11-220501098-AA1-EV01  
**COMPETENCIA:** 220501098 - Controlar la calidad del servicio de software de acuerdo con los estándares técnicos.  
**ACTIVIDAD DE APRENDIZAJE:** GA11-220501098-AA1 - Aplicar los instrumentos de calidad de software, de acuerdo con los estándares.  
**FASE DEL PROYECTO:** Fase 5 - Evaluación | **ACTIVIDAD DE PROYECTO:** AP9 / AP11  
**INSTRUMENTO DE EVALUACIÓN:** IE-GA11-220501098-AA1-EV01  
**APRENDIZ:** Karen Yuliana Campo  
**PROYECTO FORMATIVO:** Sistema de Gestión Gastronómica y Comercio Electrónico "Pizzería Gourmet Bella Italia Popayán"  
**LUGAR Y FECHA:** Popayán, Cauca - Noviembre de 2026  

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

En la ingeniería de software moderna, la calidad ya no es considerada una etapa final de inspección o un filtro reactivo antes del despliegue, sino un principio rector transversal que impregna cada una de las actividades del ciclo de vida del desarrollo. La competencia **220501098: Controlar la calidad del servicio de software de acuerdo con los estándares técnicos** establece como propósito dotar al tecnólogo ADSO de las capacidades para caracterizar, medir, auditar y optimizar los procesos de construcción de software conforme a marcos y modelos internacionales reconocidos.

El presente documento técnico y la infografía gráfica asociada tienen como objetivo desglosar los fundamentos teóricos, metodológicos y prácticos que sustentan la calidad en los procesos de desarrollo de software. Tomando como caso de aplicación empírica el proyecto formativo **"Pizzería Gourmet Bella Italia Popayán"**, desarrollado por la aprendiz **Karen Yuliana Campo**, se ilustra de manera pedagógica y rigurosa cómo interactúan los modelos de referencia (CMMI-DEV, ISO/IEC 12207, ISO/IEC 29110 y marcos ágiles Scrum/XP) a lo largo de las distintas fases del ciclo de vida, garantizando soluciones robustas, seguras, escalables y con un alto nivel de satisfacción del usuario.

---

## 2. CONCEPTOS FUNDAMENTALES DE LA CALIDAD DEL SOFTWARE

### 2.1. Diferencia entre Calidad de Proceso (QA) y Calidad de Producto (QC)

Uno de los pilares del aseguramiento de la calidad es la distinción operativa entre el proceso mediante el cual se fabrica el software y las características tangibles del producto resultante:

| Dimensión | Aseguramiento de Calidad de Proceso (QA - Quality Assurance) | Control de Calidad de Producto (QC - Quality Control) |
| :--- | :--- | :--- |
| **Enfoque** | Proactivo y preventivo. Orientado a evitar la inserción de defectos en el flujo de trabajo. | Reactivo y detectivo. Orientado a identificar y aislar defectos presentes en los entregables. |
| **Objeto de Evaluación** | Procesos, metodologías, estándares de codificación, flujos de revisión por pares y pipelines CI/CD. | Código fuente ejecutable, artefactos intermedios, bases de datos, APIs y pantallas de usuario. |
| **Responsabilidad** | Todo el equipo de ingeniería y líderes de proceso (cultura colectiva de calidad). | Equipo de pruebas (Testers, QA Engineers) y usuarios en pruebas de aceptación (UAT). |
| **Estándares Guía** | ISO/IEC 12207, CMMI-DEV, ISO/IEC 29110, SPICE (ISO/IEC 33000). | ISO/IEC 25010 (SQuaRE), IEEE 829 / ISO/IEC/IEEE 29119. |
| **Premisa Clave** | *"Un proceso maduro, controlado y reproducible produce consistentemente productos de alta calidad."* | *"La verificación sistemática confirma que el producto cumple con los requisitos especificados."* |

### 2.2. Principios Rectores de la Calidad del Software
1. **Prevención sobre Corrección:** El costo de corregir un defecto en fases tempranas (análisis o diseño) es entre 10 y 100 veces menor que solucionarlo en producción (Regla de Boehm).
2. **Mejora Continua (Ciclo PDCA / Deming):** Planificar (Plan), Hacer (Do), Verificar (Check) y Actuar (Act) como mecanismo evolutivo en cada iteración o sprint.
3. **Trazabilidad Bidireccional:** Capacidad de seguir el rastro de un requisito desde su necesidad de negocio hasta el código fuente, la prueba automatizada y el caso de aceptación UAT.
4. **Cultura de Calidad Compartida:** La calidad no es potestad exclusiva del área de pruebas; involucra a desarrolladores, analistas, diseñadores UX y clientes.

### 2.3. Costos de la Calidad (Cost of Quality - CoQ)
El modelo de Costos de la Calidad clasifica las inversiones y pérdidas asociadas a la calidad en cuatro categorías:
* **Costos de Prevención:** Capacitación técnica, adopción de estándares (Clean Code, PEP 8), configuración de linters, diseño de arquitectura desacoplada.
* **Costos de Evaluación:** Revisiones de código (Pull Requests), ejecución de suites de pruebas unitarias/integración, auditorías de seguridad SAST/DAST.
* **Costos de Falla Interna:** Defectos detectados antes de la entrega al cliente (bugs en entorno de staging, refactorización forzada, retrabajo en sprints).
* **Costos de Falla Externa:** Incidentes en producción reportados por usuarios finales (caídas del servicio POS, inconsistencias en facturación DIAN, pérdida de reputación y penalizaciones por SLA).

---

## 3. CICLO DE VIDA DEL DESARROLLO DE SOFTWARE (SDLC) CON LINEAMIENTOS DE CALIDAD

El Ciclo de Vida del Software se estructura en fases secuenciales e iterativas, cada una con compuertas de calidad (*Quality Gates*) y criterios de entrada/salida estrictos:

```
[ Requisitos & Análisis ] ---> [ Diseño & Arquitectura ] ---> [ Codificación & Construcción ]
          |                               |                                |
     Quality Gate 1                  Quality Gate 2                   Quality Gate 3
(IEEE 830 / ISO 29148)           (Patrones & ISO 42010)           (Linters, Clean Code, CI)
          |                               |                                |
          v                               v                                v
[ Verificación & Pruebas ] ---> [ Despliegue & DevOps ] ---> [ Operación & Mantenimiento ]
          |                               |                                |
     Quality Gate 4                  Quality Gate 5                   Quality Gate 6
 (Pirámide de Testing, UAT)     (Docker, Quality Gates)             (SLA, APM, MTTR)
```

### 3.1. Fase 1: Ingeniería de Requisitos y Análisis
* **Objetivo de Calidad:** Asegurar que los requerimientos sean completos, consistentes, verificables, sin ambigüedades y alineados con las expectativas del negocio.
* **Estándares y Buenas Prácticas:** IEEE 830 / ISO/IEC/IEEE 29148. Redacción de Historias de Usuario con criterios de aceptación en formato BDD/Gherkin (*Dado-Cuando-Entonces*).
* **Instrumento de Calidad:** Matriz de Trazabilidad de Requisitos (RTM - *Requirements Traceability Matrix*).
* **Aplicación en "Bella Italia Popayán":** Especificación del Requisito RF-POS-01 (Ventas de salón y selección de ingredientes especiales) con criterios de validación de cálculo de impuestos y límite de crédito.

### 3.2. Fase 2: Diseño y Arquitectura de Software
* **Objetivo de Calidad:** Diseñar una estructura de componentes con alta cohesión y bajo acoplamiento que soporte atributos de calidad (mantenibilidad, seguridad, rendimiento y escalabilidad).
* **Estándares y Buenas Prácticas:** ISO/IEC/IEEE 42010. Patrones arquitectónicos probados (MVC, Clean Architecture, Arquitectura Hexagonal / Puertos y Adaptadores). Diagramas UML 2.5 (Casos de uso, secuencia, entidad-relación y despliegue).
* **Métricas de Calidad:** Acoplamiento entre Objetos (CBO), Falta de Cohesión en Métodos (LCOM) y Profundidad del Árbol de Herencia (DIT).
* **Aplicación en "Bella Italia Popayán":** Separación estricta entre la capa de presentación Web/KDS, la capa de servicios de dominio (gestión de recetas, cálculo de costos) y el repositorio de persistencia PostgreSQL/JDBC.

### 3.3. Fase 3: Construcción y Codificación
* **Objetivo de Calidad:** Transformar el diseño en código fuente limpio, legible, mantenible y libre de vulnerabilidades de seguridad.
* **Estándares y Buenas Prácticas:** Guías de estilo oficiales (Clean Code de Robert C. Martin, Google Style Guides, PEP 8 para Python, ESLint/Prettier para JavaScript/Node.js). Revisiones sistemáticas de código entre pares (*Peer Code Reviews*) a través de Pull Requests protegidos en GitHub.
* **Instrumentos de Calidad:** Herramientas de Análisis Estático de Código (SAST - SonarQube, Semgrep) y ganchos de pre-commit (*pre-commit hooks*).
* **Aplicación en "Bella Italia Popayán":** Reglas automáticas en git pre-commit que bloquean commits si existen errores de linter, contraseñas quemadas o complejidad ciclomática mayor a 10 por método.

### 3.4. Fase 4: Verificación y Pruebas de Software (Testing)
* **Objetivo de Calidad:** Comprobar empíricamente que el software satisface las especificaciones funcionales y no funcionales, detectando discrepancias tempranas.
* **Estándares y Buenas Prácticas:** Estándar internacional ISO/IEC/IEEE 29119 (anteriormente IEEE 829). Implementación de la Pirámide de Pruebas:
  1. *Pruebas Unitarias (Base - 70%):* Verificación aislada de clases, algoritmos y funciones puras mediante mocks y stubs (Node.js test runner, Jest).
  2. *Pruebas de Integración (Cuerpo - 20%):* Validación de interfaces entre controladores, base de datos y servicios REST.
  3. *Pruebas de Sistema y E2E (Cúspide - 10%):* Simulación de navegación de usuario completa (Playwright, Cypress).
  4. *Pruebas de Aceptación del Cliente (UAT):* Protocolo formal ejecutado por los usuarios líderes (Cajeros, Chef, Gerente) con actas de conformidad.
* **Métricas de Calidad:** Porcentaje de Cobertura de Código (*Code Coverage* >= 85%), Tasa de Aprobación de Pruebas (*Test Pass Rate* = 100%), Densidad de Defectos (*Defects/KLOC*).

### 3.5. Fase 5: Despliegue, Integración y Entrega Continua (DevOps)
* **Objetivo de Calidad:** Garantizar despliegues reproducibles, predecibles, automatizados y con nulo tiempo de indisponibilidad (*Zero Downtime*).
* **Estándares y Buenas Prácticas:** Contenedorización inmutable con Docker y Docker Compose. Pipelines CI/CD automatizados (GitHub Actions) con *Quality Gates*: si las pruebas no pasan o la cobertura baja, el despliegue a producción se cancela automáticamente.
* **Aplicación en "Bella Italia Popayán":** Creación de entornos espejo aislados: *Ambiente de Pruebas/Staging* y *Ambiente de Producción Local* desplegados en contenedores Linux Alpine optimizados.

### 3.6. Fase 6: Operación, Mantenimiento y Evolución
* **Objetivo de Calidad:** Mantener la estabilidad operativa, resolver contingencias en tiempos pactados y gestionar la deuda técnica.
* **Estándares y Buenas Prácticas:** Acuerdos de Nivel de Servicio (SLA), monitoreo continuo del rendimiento de aplicaciones (APM), bitácoras de eventos (*logging* estructurado en formato JSON con Winston/Pino).
* **Métricas de Calidad:** Tiempo Medio Entre Fallas (MTBF - *Mean Time Between Failures*), Tiempo Medio de Reparación (MTTR - *Mean Time To Repair*), Disponibilidad del Servicio (Uptime >= 99.8%).

---

## 4. MODELOS DE REFERENCIA PARA LA CALIDAD EN EL PROCESO

Para estandarizar y certificar la capacidad de una organización o equipo de desarrollo se emplean modelos de referencia internacionales:

```
+-----------------------------------------------------------------------------------+
|               MODELOS DE REFERENCIA PARA LA CALIDAD DEL SOFTWARE                  |
+---------------------+---------------------+------------------+--------------------+
|     CMMI-DEV        |    ISO/IEC 12207    |  ISO/IEC 29110   |   MARCOS ÁGILES    |
| (Madurez & Capacid.)| (Ciclo de Vida SW)  | (PyMEs / VSEs)   |   (Scrum & XP)     |
+---------------------+---------------------+------------------+--------------------+
| Nivel 1: Inicial    | Procesos Primarios  | Perfil de Entrada| Sprints & Retros   |
| Nivel 2: Gestionado | Procesos de Soporte | Perfil Básico    | Definition of Done |
| Nivel 3: Definido   | Procesos Organizac. | Perfil Intermedio| TDD & Pair Progr.  |
| Nivel 4: Cuantitativo|                    | Perfil Avanzado  | Refactoring Contin.|
| Nivel 5: Optimizando|                     |                  | CI / CD Automático |
+---------------------+---------------------+------------------+--------------------+
```

### 4.1. CMMI-DEV v2.0 (Capability Maturity Model Integration for Development)
Desarrollado originalmente por el Software Engineering Institute (SEI) y gestionado por ISACA, evalúa la madurez de los procesos organizacionales en cinco niveles progresivos:
* **Nivel 1 - Inicial (Caótico / Ad-hoc):** Los procesos son impredecibles, poco controlados y reactivos. El éxito depende exclusivamente del esfuerzo heroico de individuos.
* **Nivel 2 - Gestionado (Managed):** Los proyectos se planifican, ejecutan, miden y controlan a nivel individual. Existe gestión de requisitos, estimación de costos y aseguramiento básico.
* **Nivel 3 - Definido (Defined):** Los procesos están estandarizados a nivel de toda la organización, documentados en guías institucionales y adaptados formalmente a cada proyecto.
* **Nivel 4 - Cuantitativamente Gestionado (Quantitatively Managed):** Se emplean técnicas estadísticas y cuantitativas para controlar y predecir el rendimiento de los subprocesos.
* **Nivel 5 - En Optimización (Optimizing):** Enfoque sistemático en la mejora continua mediante innovación incremental y tecnológica, analizando causas raíz de desviaciones.

### 4.2. ISO/IEC 12207: Procesos del Ciclo de Vida del Software
Es el marco normativo internacional que establece la arquitectura común para el ciclo de vida del software, dividiendo las actividades en tres grandes grupos:
1. **Procesos Primarios:** Adquisición, suministro, desarrollo (requisitos, arquitectura, diseño, construcción, integración, pruebas), operación y mantenimiento.
2. **Procesos de Soporte:** Documentación, gestión de la configuración (SCM con Git), aseguramiento de calidad (QA), verificación, validación, revisión conjunta y auditoría.
3. **Procesos Organizacionales:** Gestión de proyectos, infraestructura, gestión del portafolio, recursos humanos y mejora del proceso.

### 4.3. ISO/IEC 29110: Perfiles para Muy Pequeñas Entidades (VSEs - Very Small Entities)
Específicamente diseñado para empresas, proyectos o equipos de desarrollo de hasta 25 personas (como el equipo de "Bella Italia Popayán"):
* Elimina la excesiva burocracia documental de CMMI o ISO 9001.
* Define cuatro perfiles de madurez: *Entrada*, *Básico*, *Intermedio* y *Avanzado*.
* El **Perfil Básico** articula dos procesos medulares:
  1. **Gestión de Proyectos (PM - Project Management):** Planificación, monitoreo de hitos, asignación de responsabilidades y cierre contractual.
  2. **Implementación de Software (SI - Software Implementation):** Análisis de requerimientos, diseño arquitectónico, construcción de componentes, pruebas de integración y entrega formal.

### 4.4. Integración de Calidad en Marcos Ágiles (Scrum & Extreme Programming)
La calidad en metodologías ágiles no se delega a un departamento aislado, sino que forma parte intrínseca de los rituales y prácticas del equipo:
* **Definition of Ready (DoR):** Criterios rigurosos que una Historia de Usuario debe cumplir antes de entrar al Sprint (estimada, sin dependencias bloqueantes, criterios de aceptación definidos).
* **Definition of Done (DoD):** Lista de verificación de calidad obligatoria para dar por finalizada una tarea (código revisado por pares, pruebas unitarias pasando al 100%, documentación técnica actualizada, desplegado en ambiente de pruebas).
* **Extreme Programming (XP) - Prácticas de Ingeniería:** Desarrollo Guiado por Pruebas (TDD), Programación en Parejas (*Pair Programming*), Refactorización continua y Propiedad Colectiva del Código.
* **Sprint Retrospective:** Ceremonia de inspección y adaptación al cierre de cada iteración enfocada en optimizar el proceso de trabajo del equipo.

---

## 5. CUADRO COMPARATIVO DE MODELOS DE CALIDAD

| Criterio | CMMI-DEV | ISO/IEC 12207 | ISO/IEC 29110 (VSE) | Marcos Ágiles (Scrum/XP) |
| :--- | :--- | :--- | :--- | :--- |
| **Tipo de Enfoque** | Modelo de madurez por capacidades. | Estándar prescriptivo de ciclo de vida. | Guía práctica adaptada a micro y pequeñas entidades. | Marco empírico iterativo e incremental. |
| **Público Objetivo** | Grandes corporaciones y factorías de software globales. | Organizaciones medianas y grandes con contratos formales. | Equipos de 1 a 25 desarrolladores (PyMEs, startups). | Equipos multidisciplinarios ágiles (5-9 personas). |
| **Carga Documental** | Muy alta (políticas, métricas formales, auditorías). | Alta (planes de proceso, registros y contratos). | Equilibrada y ligera (planes de proyecto, actas y bitácoras). | Mínima y funcional (*"Software funcionando sobre documentación extensiva"*). |
| **Flexibilidad** | Rigurosa y estructurada. | Moderada (requiere adaptación / *tailoring*). | Muy alta (fácil adopción en contextos locales). | Máxima (adaptable al ritmo del cambio del negocio). |
| **Aplicabilidad en Bella Italia** | Referente conceptual de madurez (Niveles 2-3). | Estructuración de procesos primarios y de soporte. | **Modelo principal adoptado** para la gestión y entrega del software. | **Metodología operativa diaria** (Sprints de 2 semanas, DoD, TDD). |

---

## 6. INSTRUMENTOS Y ARTEFACTOS PARA DOCUMENTAR LA CALIDAD

Para tangibilizar el aseguramiento de la calidad en las actividades cotidianas del proyecto, se implementan los siguientes instrumentos técnicos:

1. **Listas de Chequeo de Calidad (Checklists):** Instrumentos estandarizados de verificación binaria (Cumple / No Cumple / No Aplica) aplicados en revisiones de requerimientos, diseño de base de datos, código y despliegue.
2. **Bitácora de Defectos e Incidencias (Bug Tracker):** Registro estructurado de incidencias donde se documenta ID, fecha, módulo afectado, severidad (Crítica, Mayor, Menor, Trivial), prioridad, pasos para reproducir, responsable y estado (Abierto, En Progreso, Resuelto, Verificado).
3. **Métricas de Rendimiento y Calidad de Proceso:**
   * *Densidad de Defectos:* Defectos encontrados / Tamaño del software (KLOC o Puntos de Historia).
   * *Eficacia en la Eliminación de Defectos (DRE - Defect Removal Efficiency):* $\text{DRE} = \frac{D_{\text{internos}}}{D_{\text{internos}} + D_{\text{producción}}} \times 100\%$
   * *Cobertura de Pruebas Automatizadas:* Líneas de código ejecutadas por las pruebas / Total de líneas ejecutables (meta: >= 85%).
   * *Lead Time y Cycle Time:* Tiempos de tránsito desde la concepción de una historia de usuario hasta su entrega a producción.

---

## 7. CONTEXTUALIZACIÓN PRÁCTICA: PROYECTO "PIZZERÍA GOURMET BELLA ITALIA POPAYÁN"

En el proyecto formativo de **Karen Yuliana Campo**, la calidad de proceso no fue una teoría abstracta, sino un conjunto de disciplinas aplicadas rigurosamente en la construcción de los cuatro módulos del sistema:

```
+---------------------------------------------------------------------------------------------------+
|               ASEGURAMIENTO DE CALIDAD EN "PIZZERÍA GOUMET BELLA ITALIA POPAYÁN"                  |
+--------------------------+---------------------------+-----------------------+--------------------+
|    Módulo 1: Auth & PIN  |   Módulo 2: POS Gourmet   |  Módulo 3: KDS Cocina | Módulo 4: Factura  |
+--------------------------+---------------------------+-----------------------+--------------------+
| - Bloqueo 3 intentos     | - Validación stock tiempo | - Semáforo visual     | - Cálculo UVT/IVA  |
| - Hashing bcrypt 12 salt |   real (recetas caucanas) | - WebSockets < 200ms  | - Formato DIAN XML |
| - Roles estrictos RBAC   | - Transacciones ACID      | - Cola FIFO pedidos   | - Pagos mixtos UAT |
| QA: Test unitario Jest   | QA: Mock de inventario    | QA: Simulación latencia| QA: Validación CUFE|
+--------------------------+---------------------------+-----------------------+--------------------+
```

1. **Módulo 1 - Seguridad y Control de Acceso (Auth con PIN y RBAC):**
   * *Lineamiento de Calidad:* Prevención de accesos no autorizados y ataques de fuerza bruta.
   * *Control de Calidad:* Pruebas unitarias automatizadas verificando que al tercer intento fallido de PIN, la terminal bloquee al operador durante 5 minutos y registre la alerta en el log de auditoría.
2. **Módulo 2 - Terminal de Punto de Venta (POS Gourmet):**
   * *Lineamiento de Calidad:* Integridad referencial y cálculo financiero exacto para productos locales (Pizza Pipiana, Champiñones al Ajillo, Salchipapas Gourmet).
   * *Control de Calidad:* Transacciones atómicas ACID; si falla el registro de un ítem, la venta completa hace rollback impidiendo descuadres de caja.
3. **Módulo 3 - Monitor de Cocina (KDS - Kitchen Display System):**
   * *Lineamiento de Calidad:* Sincronización en tiempo real y alertas semafóricas (Verde < 10 min, Amarillo 10-18 min, Rojo > 18 min).
   * *Control de Calidad:* Pruebas de estrés y latencia de WebSockets simulando 50 comandas simultáneas con respuesta menor a 200 ms.
4. **Módulo 4 - Facturación Electrónica DIAN y Cierre de Caja:**
   * *Lineamiento de Calidad:* Conformidad fiscal colombiana y soporte para pagos divididos (Efectivo, Tarjeta, Transferencia Bancolombia/Nequi).
   * *Control de Calidad:* Pruebas UAT aprobadas al 100% por Don Giuseppe Rossi (Gerente) y Carlos Gómez (Cajero Líder), con emisión exitosa de comprobantes y cuadre contra base de datos.

---

## 8. FICHA TÉCNICA DE LA INFOGRAFÍA OFICIAL

* **Título de la Infografía:** "Procesos de Desarrollo de Software y Lineamientos de Calidad"
* **Formato de Salida:** PDF Vectorial de Alta Fidelidad y PNG Ultra HD (1400 x 4200 px).
* **Paleta Cromática Institucional:** Verde SENA (`#39A900`), Azul Técnico (`#0d1b2a` / `#1b263b`), Blanco Neutro (`#FFFFFF`), Acentos de Alerta (`#f77f00` y `#d62828`).
* **Tipografías:** Segoe UI, Inter, Roboto (familias modernas y altamente legibles).
* **Bloques Temáticos Representados:**
  1. *Encabezado Institucional y Metadatos:* Logo SENA, Ficha 3186681, Aprendiz Karen Campo.
  2. *Fundamentos Esenciales:* QA vs. QC y Pirámide de Inversión de Calidad.
  3. *Flujograma SDLC con Compuertas de Calidad:* Las 6 fases con sus estándares guía.
  4. *Cuadrante de Modelos de Referencia:* CMMI-DEV, ISO/IEC 12207, ISO/IEC 29110 y Scrum/XP.
  5. *Pirámide de Pruebas de Software:* Distribución porcentual y niveles de testing.
  6. *Instrumentos de Medición:* Checklists, Bug Tracker, DRE y Cobertura.
  7. *Caso Aplicado "Bella Italia Popayán":* Métricas reales y módulos gastronómicos.
  8. *Conclusiones Clave y Cierre:* El impacto de la calidad en la competitividad profesional.

---

## 9. CONCLUSIONES

1. **La calidad no es un accidente, es el resultado de un proceso disciplinado:** La adopción de estándares internacionales como ISO/IEC 12207 e ISO/IEC 29110 permite a equipos de desarrollo de cualquier escala transitar de la improvisación artesanal a una práctica de ingeniería predecible y profesional.
2. **Sinergia entre marcos ágiles y modelos de calidad:** Lejos de ser incompatibles, metodologías como Scrum y XP potencian los objetivos de calidad al integrar prácticas como TDD, revisiones continuas y criterios DoD/DoR en cada iteración.
3. **El proyecto "Bella Italia Popayán" como caso de éxito:** La implementación práctica de compuertas de calidad, pruebas automatizadas y pruebas UAT demostró que la prevención de defectos ahorra costos de retrabajo y garantiza la satisfacción total del cliente y de los usuarios operativos.

---

## 10. REFERENCIAS Y BIBLIOGRAFÍA

1. **SENA (2024).** *Componente Formativo: Fundamentos de calidad del software*. Tecnólogo en Análisis y Desarrollo de Software (ADSO). Servicio Nacional de Aprendizaje.
2. **ISO/IEC (2017).** *ISO/IEC/IEEE 12207: Systems and software engineering — Software life cycle processes*. International Organization for Standardization.
3. **ISO/IEC (2018).** *ISO/IEC 29110: Software engineering — Lifecycle profiles for Very Small Entities (VSEs)*. ISO/IEC JTC 1/SC 7.
4. **CMMI Institute / ISACA (2018).** *CMMI-DEV V2.0: Capability Maturity Model Integration for Development*. ISACA.
5. **Pressman, R. S., & Maxim, B. R. (2021).** *Ingeniería del Software: Un enfoque práctico* (9.ª ed.). McGraw-Hill Education.
6. **Sommerville, I. (2019).** *Ingeniería del Software* (10.ª ed.). Pearson Educación.
7. **Martin, R. C. (2008).** *Clean Code: A Handbook of Agile Software Craftsmanship*. Prentice Hall.
8. **Beck, K. (2003).** *Test-Driven Development: By Example*. Addison-Wesley Professional.
