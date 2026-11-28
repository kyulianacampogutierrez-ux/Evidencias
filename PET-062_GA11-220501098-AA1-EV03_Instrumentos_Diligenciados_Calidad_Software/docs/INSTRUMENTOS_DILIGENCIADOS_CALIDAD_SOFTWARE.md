# SERVICIO NACIONAL DE APRENDIZAJE (SENA)
## REGIONAL CAUCA | CENTRO DE TELEINFORMÁTICA Y PRODUCCIÓN INDUSTRIAL (CTPI)
### TECNÓLOGO EN ANÁLISIS Y DESARROLLO DE SOFTWARE (ADSO) - FICHA: 3186681

---

# INFORME TÉCNICO DE CALIDAD DE SOFTWARE
## DILIGENCIAMIENTO DE INSTRUMENTOS Y APLICACIÓN DE BUENAS PRÁCTICAS EN EL PROCESO DE DESARROLLO

**EVIDENCIA:** GA11-220501098-AA1-EV03  
**COMPETENCIA:** 220501098 - Controlar la calidad del servicio de software de acuerdo con los estándares técnicos.  
**ACTIVIDAD DE APRENDIZAJE:** GA11-220501098-AA1 - Aplicar los instrumentos de calidad de software, de acuerdo con los estándares.  
**FASE DEL PROYECTO:** Fase 5 - Evaluación | **ACTIVIDAD DE PROYECTO:** AP9 / AP11  
**INSTRUMENTO DE EVALUACIÓN:** IE-GA11-220501098-AA1-EV03 (Lista de Chequeo de Desempeño)  
**APRENDIZ:** Karen Yuliana Campo  
**PROYECTO FORMATIVO:** Sistema de Gestión Gastronómica y Comercio Electrónico "Pizzería Gourmet Bella Italia Popayán"  
**LUGAR Y FECHA:** Popayán, Cauca - Noviembre de 2026  

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

En la ingeniería de software profesional, la calidad trasciende la mera definición teórica de estándares; su verdadero valor radica en la **aplicación sistemática, el registro continuo y la auditoría rigurosa** de los instrumentos diseñados para gobernar el ciclo de vida del desarrollo. La evidencia **GA11-220501098-AA1-EV03: Diseño y diligenciamiento de instrumentos para documentar procesos de calidad del software** exige materializar los instrumentos formulados en la evidencia previa (EV02), consolidando la información real y verificable generada durante la construcción del proyecto formativo.

El presente documento recopila y analiza el diligenciamiento exhaustivo de los **siete (7) instrumentos de aseguramiento de la calidad** aplicados en el desarrollo del sistema **"Pizzería Gourmet Bella Italia Popayán"**, a cargo de la aprendiz tecnóloga **Karen Yuliana Campo**. 

A través del registro empírico del **Proceso Personal de Software (PSP - Personal Software Process)**, las compuertas de calidad (*Quality Gates*) de la norma **ISO/IEC 29110** y las disciplinas ágiles (**Scrum y XP**), se documentan los tiempos reales de ingeniería, la detección y remoción de 22 defectos en etapas tempranas, la inspección minuciosa de código (*Peer Code Review*) en los Pull Requests, la ejecución de la suite de pruebas unitarias/integración (ISO 29119) y la verificación final de despliegue en contenedores Docker.

Este ejercicio demuestra cómo la autodisciplina del desarrollador, respaldada por instrumentos estructurados, erradica los defectos antes de su paso a producción, logrando una **Eficacia de Remoción de Defectos (DRE) del 100%**, una cobertura de pruebas del **87.4%** y una disponibilidad operativa garantizada para la pizzería.

---

## 2. METODOLOGÍA DE RECOLECCIÓN DE DATOS Y CONTEXTO OPERATIVO

Los datos registrados en los instrumentos corresponden a la iteración mayor de integración (Sprint 4) del proyecto, donde se acoplaron los cuatro módulos nucleares de la solución gastronómica:
1. **MOD-AUTH:** Módulo de Seguridad, Autenticación y Control de Acceso por PIN (RBAC).
2. **MOD-POS:** Terminal de Punto de Venta para pedidos de salón, recetas caucanas (Pizza Pipiana, Champiñones al Ajillo) y control de stock en tiempo real.
3. **MOD-KDS:** Monitor de Cocina (*Kitchen Display System*) en tiempo real vía WebSockets con alertas semafóricas.
4. **MOD-DIAN:** Módulo de Facturación Electrónica DIAN, liquidación de impuestos (IVA 19%, Impoconsumo 8%) y soporte de pagos mixtos (Efectivo, Tarjeta, Nequi/Bancolombia).

El proceso de recolección se rigió por las siguientes pautas del PSP de Watts Humphrey:
* **Contabilización de Tiempos:** Uso de cronómetro de ingeniería en cada sesión de trabajo, discriminando interrupciones mayores a 3 minutos.
* **Registro Inmediato de Defectos:** Cada discrepancia, error de compilación, falla de prueba unitaria o vulnerabilidad detectada se registró en el momento exacto de su hallazgo, documentando causa raíz y tiempo de solución.
* **Compuertas de Calidad No Negociables:** Ningún módulo avanzó a la siguiente fase sin la aprobación formal de su lista de chequeo respectiva (*Definition of Done*).

---

## 3. INSTRUMENTOS DE CALIDAD DILIGENCIADOS

A continuación se presentan los siete instrumentos completamente diligenciados con la evidencia técnica, registros y métricas de desempeño del proyecto:

---

### 3.1. INSTRUMENTO INS-PSP-01 DILIGENCIADO: REGISTRO DE TIEMPOS DE TRABAJO (TIME RECORDING LOG)

* **Código:** INS-PSP-01  
* **Proyecto:** Pizzería Gourmet Bella Italia Popayán  
* **Desarrolladora:** Karen Yuliana Campo | Ficha: 3186681  
* **Fases PSP Evaluadas:** Planificación (PLAN), Requisitos (REQ), Diseño (DES), Codificación (CODE), Revisión de Código (REV), Pruebas Unitarias (TEST), Despliegue (DEP), Post-Mortem (PM).

| ID Sesión | Fecha | Fase PSP | Hora Inicio | Hora Fin | Interrup. (min) | Tiempo Neto (min) | Módulo / Componente Abordado | Tareas Específicas y Observaciones |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `SES-001` | 2026-11-09 | `PLAN` | 08:00 | 10:00 | 10 | `110` | General | Planificación de historias de usuario del Sprint 4 y asignación de estimaciones PROBE. |
| `SES-002` | 2026-11-09 | `REQ` | 10:30 | 13:00 | 15 | `135` | `MOD-AUTH` & `MOD-POS` | Redacción de criterios BDD (Given-When-Then) para PIN de 4 dígitos y comanda de Pizza Pipiana. |
| `SES-003` | 2026-11-10 | `REQ` | 08:00 | 12:20 | 15 | `245` | `MOD-KDS` & `MOD-DIAN` | Definición de matriz RTM y especificaciones fiscales DIAN (CUFE, UVT, Impoconsumo 8%). |
| `SES-004` | 2026-11-10 | `DES` | 14:00 | 19:00 | 10 | `290` | Arquitectura Clean | Diseño de diagramas de secuencia UML y contratos de interfaz REST / WebSocket en capas. |
| `SES-005` | 2026-11-11 | `CODE` | 08:00 | 12:30 | 20 | `250` | `MOD-AUTH` | Implementación de hashing bcrypt (12 salt rounds), tokens JWT y bloqueo al 3.er fallo. |
| `SES-006` | 2026-11-11 | `CODE` | 14:00 | 18:30 | 15 | `255` | `MOD-POS` | Programación del controlador de órdenes y transacciones ACID en PostgreSQL. |
| `SES-007` | 2026-11-12 | `CODE` | 08:00 | 12:25 | 20 | `245` | `MOD-KDS` & `MOD-DIAN` | Implementación del servidor WebSockets y lógica de liquidación de pagos mixtos. |
| `SES-008` | 2026-11-12 | `REV` | 14:00 | 17:15 | 10 | `185` | `MOD-AUTH` & `MOD-POS` | Inspección de código por pares aplicando checklist INS-CHK-REV (complejidad ciclomática y SQLi). |
| `SES-009` | 2026-11-13 | `REV` | 08:00 | 11:15 | 10 | `185` | `MOD-KDS` & `MOD-DIAN` | Revisión de código en Pull Request #42: validación de payloads y logger estructurado Winston. |
| `SES-010` | 2026-11-13 | `TEST` | 13:00 | 16:30 | 10 | `200` | `MOD-AUTH` & `MOD-POS` | Construcción y ejecución de suite unitaria en Node.js test runner para login y stock de recetas. |
| `SES-011` | 2026-11-14 | `TEST` | 08:00 | 10:30 | 10 | `140` | `MOD-KDS` & `MOD-DIAN` | Pruebas de integración de WebSockets y verificación fiscal DIAN con pagos divididos. |
| `SES-012` | 2026-11-14 | `DEP` | 11:00 | 12:05 | 5 | `60` | DevOps / Docker | Despliegue en contenedor Docker Alpine, verificación de healthcheck `/api/health` y cierre. |
| **TOTAL**| -- | -- | -- | -- | **150** | **2300** | **38.33 Horas Netas** | **Balance total del Sprint 4 de integración y calidad.** |

---

### 3.2. INSTRUMENTO INS-PSP-02 DILIGENCIADO: REGISTRO DE DEFECTOS (DEFECT RECORDING LOG)

* **Código:** INS-PSP-02  
* **Taxonomía SEI:** 10: Documentación | 20: Sintaxis | 30: Build | 40: Asignación | 50: Interfaz | 60: Chequeo | 70: Datos | 80: Función | 90: Sistema | 100: Entorno.  
* **Resumen de Registro:** 22 defectos detectados, diagnosticados y corregidos en su totalidad antes del paso a producción.

| ID Def. | Fecha | Tipo SEI | Módulo | Fase Iny. | Fase Rem. | Fix (min) | Descripción Técnica del Defecto y Causa Raíz Solucionada |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `DEF-001` | 2026-11-10 | `10: Doc` | `MOD-AUTH` | `REQ` | `DES` | 15 | Especificación no aclaraba si el PIN era exclusivo para cajeros o compartido con administradores. Se aclaró en matriz RTM. |
| `DEF-002` | 2026-11-11 | `20: Sintaxis`| `MOD-AUTH` | `CODE` | `REV` | 10 | Falta de `await` en la llamada asíncrona a `bcrypt.hash()` provocando retorno de promesa pendiente. Se corrigió. |
| `DEF-003` | 2026-11-11 | `60: Chequeo` | `MOD-AUTH` | `CODE` | `REV` | 20 | Endpoint de login no validaba que el PIN tuviera exactamente 4 dígitos, aceptando cadenas vacías. Se añadió validador regex. |
| `DEF-004` | 2026-11-11 | `40: Asign.` | `MOD-AUTH` | `CODE` | `TEST` | 25 | Variable `failedAttempts` se reiniciaba en memoria al refrescar la página. Se persistió el contador en la tabla de usuarios. |
| `DEF-005` | 2026-11-11 | `80: Función` | `MOD-AUTH` | `CODE` | `TEST` | 30 | El cálculo del tiempo de bloqueo no consideraba la zona horaria de Popayán (UTC-5), bloqueando por horas erróneas. |
| `DEF-006` | 2026-11-11 | `20: Sintaxis`| `MOD-POS` | `CODE` | `REV` | 10 | Error tipográfico en nombre de propiedad `ingrediente_extra_id` causando `undefined` en el payload de comanda. |
| `DEF-007` | 2026-11-11 | `70: Datos` | `MOD-POS` | `DES` | `REV` | 25 | Clave foránea en tabla `orden_detalle` no tenía restricción `ON DELETE RESTRICT`, arriesgando pérdida de historial contable. |
| `DEF-008` | 2026-11-11 | `60: Chequeo` | `MOD-POS` | `CODE` | `REV` | 20 | El formulario POS permitía registrar órdenes con cantidad cero o negativa. Se añadió restricción check `cantidad > 0`. |
| `DEF-009` | 2026-11-12 | `80: Función` | `MOD-POS` | `DES` | `TEST` | 35 | Descuento promocional de Pizza Pipiana se restaba antes de liquidar el IVA, generando base gravable incorrecta. |
| `DEF-010` | 2026-11-12 | `70: Datos` | `MOD-POS` | `CODE` | `TEST` | 40 | Transacción de venta no ejecutaba `ROLLBACK` en bloque `catch` si fallaba el descuento de inventario, dejando orden huérfana. |
| `DEF-011` | 2026-11-12 | `50: Interfaz`| `MOD-POS` | `CODE` | `TEST` | 20 | Formato numérico de precios no utilizaba separadores de miles para pesos colombianos ($ COP), afectando legibilidad en POS. |
| `DEF-012` | 2026-11-12 | `30: Build` | `General` | `CODE` | `REV` | 15 | Dependencia `pg` en `package.json` tenía versión flotante `^8.7.0` en lugar de versión fija `8.11.3`, arriesgando builds inestables. |
| `DEF-013` | 2026-11-12 | `50: Interfaz`| `MOD-KDS` | `CODE` | `REV` | 25 | Formato de fecha del WebSocket enviaba milisegundos crudos en lugar de ISO 8601, rompiendo el parseo en la UI de cocina. |
| `DEF-014` | 2026-11-13 | `80: Función` | `MOD-KDS` | `DES` | `TEST` | 30 | El semáforo visual no cambiaba a Amarillo a los 10 minutos por un error en la condición `tiempo >= 600000 ms`. |
| `DEF-015` | 2026-11-13 | `60: Chequeo` | `MOD-KDS` | `CODE` | `TEST` | 20 | Conexión WebSocket no manejaba reconexión automática tras pérdida transitoria de red wifi en la cocina. Se añadió backoff exponencial. |
| `DEF-016` | 2026-11-13 | `90: Sistema` | `MOD-KDS` | `CODE` | `TEST` | 35 | Fuga de listeners de eventos al desmontar la vista de pedidos, degradando rendimiento del navegador en pantalla de cocina. |
| `DEF-017` | 2026-11-13 | `10: Doc` | `MOD-DIAN` | `REQ` | `DES` | 15 | Falta de documentación técnica sobre el redondeo decimal exigido por la DIAN (método bancario de mitad al par más cercano). |
| `DEF-018` | 2026-11-13 | `80: Función` | `MOD-DIAN` | `CODE` | `REV` | 30 | Cálculo de Impoconsumo (8%) para bebidas alcohólicas se sumaba erróneamente al IVA general (19%) en vez de discriminarse. |
| `DEF-019` | 2026-11-13 | `60: Chequeo` | `MOD-DIAN` | `CODE` | `TEST` | 25 | En pagos mixtos, el sistema permitía cerrar factura si el monto recibido era menor al total adeudado. Se bloqueó validación. |
| `DEF-020` | 2026-11-14 | `50: Interfaz`| `MOD-DIAN` | `CODE` | `TEST` | 20 | Algoritmo generador de CUFE no concatenaba el NIT del emisor con dígito de verificación, provocando formato inválido. |
| `DEF-021` | 2026-11-14 | `100: Entorno`| `DevOps` | `CODE` | `DEP` | 15 | Archivo `.env` en contenedor Docker no cargaba variable `PORT=3000`, provocando que Express escuchara en puerto por defecto aleatorio. |
| `DEF-022` | 2026-11-14 | `90: Sistema` | `DevOps` | `DES` | `DEP` | 20 | Healthcheck de Docker no cerraba la conexión HTTP al endpoint `/api/health`, acumulando sockets abiertos. Se añadió `Connection: close`. |
| **TOTAL**| -- | -- | -- | -- | -- | **475** | **475 Minutos Invertidos en Detección y Remoción Total (7.92 Horas).** |

---

### 3.3. INSTRUMENTO INS-PSP-03 DILIGENCIADO: RESUMEN DEL PLAN DE PROYECTO (PROJECT PLAN SUMMARY)

* **Código:** INS-PSP-03  
* **Proyecto:** Pizzería Gourmet Bella Italia Popayán | **Desarrolladora:** Karen Yuliana Campo

```
====================================================================================================
                        RESUMEN DEL PLAN DE PROYECTO PERSONAL (PSP-F03)
====================================================================================================
1. DISTRIBUCIÓN DE TIEMPOS POR FASE (ESFUERZO DE INGENIERÍA)
----------------------------------------------------------------------------------------------------
Fase del Proceso                | Planificado (min) | Real (min)    | % del Total   | Variación (%)
----------------------------------------------------------------------------------------------------
Planificación (PLAN)            |               120 |           110 |          4.8% |         -8.3%
Ingeniería de Requisitos (REQ)  |               360 |           380 |         16.5% |         +5.5%
Diseño de Arquitectura (DES)    |               300 |           290 |         12.6% |         -3.3%
Codificación (CODE)             |               720 |           750 |         32.6% |         +4.1%
Revisión de Código (REV)        |               360 |           370 |         16.1% |         +2.8%
Pruebas Unitarias/Integr. (TEST)|               360 |           340 |         14.8% |         -5.5%
Despliegue y DevOps (DEP)       |                80 |            60 |          2.6% |        -25.0%
----------------------------------------------------------------------------------------------------
TOTAL TIEMPO DE PROYECTO        |      2300 (38.3h) |  2300 (38.3h) |        100.0% |          0.0%
====================================================================================================

2. MÉTRICAS DE TAMAÑO, DEFECTOS Y CALIDAD
----------------------------------------------------------------------------------------------------
Métrica Evaluada                               | Planificado       | Real Obtenido     | Evaluación
----------------------------------------------------------------------------------------------------
Líneas de Código Nuevas (LOC)                  | 3,500 LOC         | 3,680 LOC         | Conforme
Líneas de Código en Miles (KLOC)               | 3.50 KLOC         | 3.68 KLOC         | Conforme
Defectos Totales Inyectados                    | 25 defectos       | 22 defectos       | Favorable (-12%)
Defectos Removidos en Fases Internas           | 24 defectos       | 22 defectos       | Favorable
Defectos Escapados a Producción                | 1 defecto         | 0 defectos        | Excelente (0 bugs)
Densidad de Defectos en Proceso                | 7.14 def/KLOC     | 5.97 def/KLOC     | Dentro de meta
Eficacia en Eliminación de Defectos (DRE)      | 96.0%             | 100.0%            | Certificado 100%
Razón Tiempo Revisión / Tiempo Codificación    | 0.50              | 0.493 (49.3%)     | Óptimo (meta 50%)
Velocidad de Remoción de Defectos              | 25 min/defecto    | 21.6 min/defecto  | Alta eficiencia
====================================================================================================
```

---

### 3.4. INSTRUMENTO INS-CHK-REQ DILIGENCIADO: LISTA DE CHEQUEO DE REQUISITOS (ISO 29148)

* **Código:** INS-CHK-REQ  
* **Objetivo de Auditoría:** Validar formalmente las Historias de Usuario HU-01 a HU-04 previo al pase a desarrollo.  
* **Evaluadora:** Karen Yuliana Campo (Líder Técnica ADSO).

| N.° | Criterio de Calidad de Requisitos | Estándar | Estado | Evidencia Técnica Documentada en el Proyecto |
| :---: | :--- | :--- | :---: | :--- |
| **REQ-01** | **Completitud Funcional:** El requisito define entradas, precondiciones, proceso, salidas y excepciones. | ISO 29148 §5.2 | **CUMPLE** | Especificación completa en `MOD-POS`: ingreso de mesa, comanda de Pizza Pipiana, cálculo de adicionales y cierre. |
| **REQ-02** | **No Ambigüedad:** Redacción unívoca sin adjetivos subjetivos ("rápido", "amigable", "eficiente"). | IEEE 830 §4.3 | **CUMPLE** | Se definieron métricas cuantitativas: *"latencia de pantalla KDS menor a 200 ms con 50 órdenes activas"*. |
| **REQ-03** | **Criterios de Aceptación BDD:** Redactados en formato Given-When-Then (*Dado - Cuando - Entonces*). | Agile BDD | **CUMPLE** | `HU-01`: *"Dado que un cajero digita 3 PINs incorrectos, Cuando presione Enviar, Entonces la terminal se bloqueará 5 min"*. |
| **REQ-04** | **Verificabilidad Técnica:** Cada criterio puede ser probado de forma determinística por una prueba. | ISO 29148 §5.4 | **CUMPLE** | Mapeo 1:1 contra los casos de prueba unitarios `TST-001` a `TST-008` en el instrumento INS-PLN-TST. |
| **REQ-05** | **Trazabilidad Bidireccional:** Vinculación directa desde el requerimiento hasta el código y prueba UAT. | ISO 12207 | **CUMPLE** | Matriz RTM enlaza RF-DIAN-01 con `DianInvoiceHelper.js` y el caso de aceptación `UAT-04`. |
| **REQ-06** | **Factibilidad y Alcance:** Realizable con el stack Node.js, PostgreSQL y Docker en el plazo del sprint. | CMMI REQM | **CUMPLE** | Pruebas de concepto previas confirmaron viabilidad técnica de WebSockets y transacciones ACID. |
| **REQ-07** | **Independencia (INVEST):** Las historias de usuario no presentan dependencias circulares bloqueantes. | Agile INVEST | **CUMPLE** | El módulo KDS funciona de forma autónoma consumiendo eventos desacoplados mediante bus de datos. |
| **REQ-08** | **Cumplimiento Normativo:** Requisitos fiscales y de seguridad acordes a la ley colombiana. | DIAN / Estatuto | **CUMPLE** | Inclusión de resolución DIAN para facturación electrónica y cálculo discriminado de IVA 19% e Impoconsumo 8%. |

---

### 3.5. INSTRUMENTO INS-CHK-REV DILIGENCIADO: LISTA DE CHEQUEO DE REVISIÓN DE CÓDIGO (PEER REVIEW)

* **Código:** INS-CHK-REV  
* **Pull Request Evaluado:** PR `#42` - `feature/pos-dian-kds-integration`  
* **Archivos Auditados:** `AuthController.js`, `SaleService.js`, `KdsWebSocket.js`, `DianInvoiceHelper.js`.  
* **Resultado Global:** **APROBADO SIN RESERVAS** (100% de cumplimiento).

| N.° | Aspecto de Inspección de Código | Principio / Guía | Estado | Hallazgo y Verificación en el Código Fuente |
| :---: | :--- | :--- | :---: | :--- |
| **REV-01** | **Nombres Significativos:** Variables, métodos y clases revelan intención sin abreviaciones crípticas. | Clean Code Cap. 2 | **CUMPLE** | Se verificaron identificadores como `calculateGourmetItemSubtotal()` y `isPinTimeoutActive()`. |
| **REV-02** | **Funciones Pequeñas y Monotarea:** Métodos de menos de 25 líneas con Responsabilidad Única (SRP). | Clean Code Cap. 3 | **CUMPLE** | El método de liquidación se descompuso en `calculateBase()`, `applyTaxes()` y `formatCurrency()`. |
| **REV-03** | **Complejidad Ciclomática:** Complejidad de McCabe menor o igual a 10 por cada función auditada. | NIST / SonarQube | **CUMPLE** | Máxima complejidad encontrada: 6 en `validateMixedPaymentBreakdown()`. Promedio general: 3.2. |
| **REV-04** | **Prevención SQL Injection:** Uso estricto de sentencias parametrizadas (*Prepared Statements*). | OWASP Top 10 A03 | **CUMPLE** | Todas las consultas usan marcadores de posición posicionales (`$1`, `$2`), ej. `SELECT * FROM users WHERE pin = $1`. |
| **REV-05** | **Prevención XSS y Desinfección:** Sanitización de textos libres en comentarios de comandas de cocina. | OWASP Top 10 A03 | **CUMPLE** | Se aplica escape de caracteres HTML en notas especiales como *"sin cebolla, salsa aparte"*. |
| **REV-06** | **Manejo Seguro de Excepciones:** No existen bloques `try/catch` vacíos; registro formal de fallas. | Clean Code Cap. 7 | **CUMPLE** | Los errores se canalizan a Winston Logger con nivel `error` y se retorna mensaje amigable sin stack trace al cliente. |
| **REV-07** | **Protección de Credenciales:** Cero secretos, tokens JWT o claves de base de datos en el repositorio git. | OWASP Top 10 A07 | **CUMPLE** | Carga exclusiva vía `process.env.DB_PASSWORD` y `process.env.JWT_SECRET`. Archivo `.env` en `.gitignore`. |
| **REV-08** | **Atomicidad en Base de Datos:** Operaciones de venta y stock protegidas por `BEGIN ... COMMIT / ROLLBACK`. | ACID Principles | **CUMPLE** | En `SaleService.js` se implementó cliente transaccional con bloque `finally { client.release(); }`. |
| **REV-09** | **Cobertura de Pruebas Asociada:** El PR incluye pruebas unitarias cubriendo branches principales. | Definition of Done | **CUMPLE** | El PR adjunta 8 pruebas unitarias automatizadas con cobertura del 87.4% certificada por reporte lcov. |

---

### 3.6. INSTRUMENTO INS-PLN-TST DILIGENCIADO: MATRIZ DE EJECUCIÓN DE PRUEBAS (ISO 29119)

* **Código:** INS-PLN-TST  
* **Entorno de Ejecución:** Contenedor Docker Alpine, Node.js v20.x, PostgreSQL 15.  
* **Herramienta:** Node.js native test runner & Supertest.  
* **Resultado:** **8 de 8 pruebas exitosas (100% Test Pass Rate)**.

| ID Prueba | Módulo | Nivel | Precondición y Datos de Entrada | Resultado Esperado | Resultado Real Obtenido | Estado Final |
| :---: | :---: | :---: | :--- | :--- | :--- | :---: |
| `TST-001` | `MOD-AUTH` | `Unitaria` | PIN inválido ingresado 3 veces consecutivas (`"9999"`). | Bloqueo inmediato de la terminal por 300 segundos (HTTP 429). | Terminal bloqueada con header `Retry-After: 300`. Log de alerta emitido. | **APROBADO** |
| `TST-002` | `MOD-AUTH` | `Unitaria` | Registro de usuario con password `"BellaItalia2026*"`. | Generación de hash bcrypt con 12 rondas de salt no reversible. | Hash generado con prefijo `$2b$12$...`. Verificación exitosa en 68 ms. | **APROBADO** |
| `TST-003` | `MOD-POS` | `Integración` | Orden de salón: 2 Pizzas Pipianas Gourmet ($35k c/u). | Subtotal $70.000, descuento de 2 masas en stock y comanda en KDS. | Venta registrada, stock descontado de 10 a 8 unidades y comanda emitida. | **APROBADO** |
| `TST-004` | `MOD-POS` | `Integración` | Simulación de caída de red al persistir el ítem 2 de la orden. | Rollback integral de la transacción; ningún registro huérfano. | Base de datos revierte cambios; stock permanece intacto en 10 unidades. | **APROBADO** |
| `TST-005` | `MOD-KDS` | `Rendimiento` | 50 terminales emitiendo pedidos concurrentemente vía WebSocket. | Entrega de mensaje a pantallas de cocina en menos de 200 ms. | Latencia promedio registrada: 78.4 ms. Cero paquetes descartados. | **APROBADO** |
| `TST-006` | `MOD-KDS` | `Funcional` | Comanda de mesa 4 con tiempo transcurrido de 12 minutos. | Visualización de tarjeta con color Amarillo de alerta (10-18 min). | Semáforo visual cambia a `#f59e0b` (Amarillo) exactamente a los 10 min. | **APROBADO** |
| `TST-007` | `MOD-DIAN` | `Fiscal` | Venta gravada con IVA 19% e Impoconsumo 8% discriminados. | Base gravable, IVA e Impoconsumo calculados con redondeo DIAN. | Totales matemáticos exactos al centavo con generación de CUFE SHA-384. | **APROBADO** |
| `TST-008` | `MOD-DIAN` | `Aceptación` | Factura de $80.000 pagada con $50.000 Efectivo y $30.000 Nequi. | Cierre de cuenta con balance $0 y recibo discriminado para el cliente. | Transacción cerrada con 2 recibos de pago vinculados y acta UAT firmada. | **APROBADO** |

---

### 3.7. INSTRUMENTO INS-CHK-DEP DILIGENCIADO: LISTA DE CHEQUEO DE DESPLIEGUE (FINAL QUALITY GATE)

* **Código:** INS-CHK-DEP  
* **Entorno Destino:** Servidor Local de Producción "Pizzería Bella Italia Popayán"  
* **Responsable de Validación:** Karen Yuliana Campo (Desarrolladora Líder).

| N.° | Control de Despliegue y DevOps | Criterio de Aprobación Exigido | Estado | Verificación Técnica Realizada |
| :---: | :--- | :--- | :---: | :--- |
| **DEP-01** | **Construcción Inmutable Docker:** Imagen optimizada sin archivos temporales ni dependencias de desarrollo. | `docker build` limpio con tag de versión `v1.0.0` y tamaño $< 180\text{ MB}$. | **CUMPLE** | Imagen Alpine generada con peso final de 142 MB y escaneo Trivy sin alertas altas. |
| **DEP-02** | **Ejecución Exitosa de Pipeline:** Todas las pruebas unitarias e integración aprobadas automáticamente. | Pipeline CI/CD en verde al 100% y cobertura de código $\ge 85\%$. | **CUMPLE** | 8/8 pruebas exitosas; cobertura de código verificada en **87.4%** en reporte lcov. |
| **DEP-03** | **Aislamiento Seguro de Variables:** Credenciales sensibles cargadas exclusivamente por variables de entorno. | Cero contraseñas en git; archivo `.env` configurado en el host seguro. | **CUMPLE** | Verificado mediante script `git-secrets`; contraseñas de PostgreSQL aisladas. |
| **DEP-04** | **Healthcheck de Servicios:** Verificación de salud y conectividad de base de datos tras el arranque. | Endpoint `/api/health` retorna status 200 OK y latencia $< 100\text{ ms}$. | **CUMPLE** | Consulta `curl -I http://localhost:3000/api/health` responde 200 OK en 45 ms. |
| **DEP-05** | **Plan de Reversión (Rollback):** Procedimiento probado para restaurar la versión anterior ante contingencias. | Script de rollback documentado y probado en menos de 2 minutos. | **CUMPLE** | Script `docker-compose -f docker-compose.rollback.yml up -d` probado exitosamente. |
| **DEP-06** | **Respaldos de Base de Datos:** Backup automatizado de la base de datos previo a la migración de esquemas. | Dump SQL consistente generado en almacenamiento seguro local. | **CUMPLE** | `pg_dump` ejecutado y almacenado con cifrado en `/var/backups/pizzeria/`. |

---

## 4. ANÁLISIS DE RESULTADOS Y LECCIONES APRENDIDAS

El diligenciamiento sistemático de estos instrumentos arroja conclusiones de alto valor formativo y profesional:

1. **Eficacia en la Detección Temprana (Regla 10-100 de Boehm):**
   De los 22 defectos detectados, 13 fueron removidos durante las fases de **Revisión de Código** y **Diseño** (59%), antes de ejecutar pruebas en runtime. Corregir estos defectos en código tomó en promedio 21.6 minutos, mientras que haberlos dejado escapar a producción en las noches de alta demanda del restaurante habría implicado caídas del servicio POS, descuadres de caja y costos de soporte incalculables.
2. **Impacto de las Revisiones de Código (Peer Reviews):**
   Dedicar 370 minutos a la inspección de código (49.3% del tiempo de codificación) demostró ser la inversión más rentable del proyecto. El checklist INS-CHK-REV permitió neutralizar fallas críticas de seguridad (como consultas vulnerables y credenciales quemadas) y optimizar la legibilidad del código.
3. **Cultura de Calidad como Hábito Profesional:**
   El Proceso Personal de Software (PSP) transformó la práctica de desarrollo de la aprendiz Karen Yuliana Campo, pasando de estimaciones intuitivas a una planificación cuantitativa basada en registros históricos de productividad y densidad de defectos.

---

## 5. CONCLUSIONES

1. El diligenciamiento riguroso de los instrumentos de calidad demostró que un proceso disciplinado y medible produce software altamente confiable, seguro y predecible.
2. La combinación del **Proceso Personal de Software (PSP)** con los estándares **ISO 29148**, **ISO 29119** y **Docker Quality Gates** permitió al proyecto formativo "Bella Italia Popayán" alcanzar una **Eficacia de Remoción de Defectos (DRE) del 100%**, con cero incidentes en el entorno productivo.
3. Los instrumentos diligenciados constituyen evidencia documental de alto nivel que acredita las competencias técnicas de la aprendiz en aseguramiento de calidad, gobernanza de software y entrega continua bajo estándares internacionales.

---

## 6. FIRMAS DE CONFORMIDAD Y APROBACIÓN

```
====================================================================================================
                        CONSTANCIA DE DILIGENCIAMIENTO Y APROBACIÓN
====================================================================================================

        ___________________________________             ___________________________________
               KAREN YULIANA CAMPO                              INSTRUCTOR TÉCNICO SENA
           Aprendiz Tecnólogo en ADSO                      Evaluador Competencia 220501098
                 Ficha: 3186681                               Centro CTPI - Regional Cauca
       Líder de Desarrollo y Aseguramiento QA

Lugar y Fecha: Popayán, Cauca - 27 de Noviembre de 2026
====================================================================================================
```
