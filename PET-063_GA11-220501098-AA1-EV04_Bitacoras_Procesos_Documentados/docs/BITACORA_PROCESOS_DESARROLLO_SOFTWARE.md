# SERVICIO NACIONAL DE APRENDIZAJE (SENA)
## REGIONAL CAUCA | CENTRO DE TELEINFORMÁTICA Y PRODUCCIÓN INDUSTRIAL (CTPI)
### TECNÓLOGO EN ANÁLISIS Y DESARROLLO DE SOFTWARE (ADSO) - FICHA: 3186681

---

# BITÁCORA TÉCNICA DE PROCESOS DE DESARROLLO
## REGISTRO DE AVANCES, OBSTÁCULOS, DECISIONES TÉCNICAS Y ASEGURAMIENTO DE CALIDAD

**EVIDENCIA:** GA11-220501098-AA1-EV04  
**COMPETENCIA:** 220501098 - Controlar la calidad del servicio de software de acuerdo con los estándares técnicos.  
**ACTIVIDAD DE APRENDIZAJE:** GA11-220501098-AA1 - Aplicar los instrumentos de calidad de software, de acuerdo con los estándares.  
**FASE DEL PROYECTO:** Fase 5 - Evaluación | **ACTIVIDAD DE PROYECTO:** AP9 / AP11  
**INSTRUMENTO DE EVALUACIÓN:** IE-GA11-220501098-AA1-EV04 (Lista de Chequeo de Desempeño)  
**APRENDIZ:** Karen Yuliana Campo  
**PROYECTO FORMATIVO:** Sistema de Gestión Gastronómica y Comercio Electrónico "Pizzería Gourmet Bella Italia Popayán"  
**LUGAR Y FECHA:** Popayán, Cauca - Noviembre de 2026  

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

En la práctica profesional de la ingeniería de software, la memoria técnica y el registro cronológico del trabajo son herramientas fundamentales para el control de calidad, la gobernanza del proyecto y la mejora continua. La competencia **220501098: Controlar la calidad del servicio de software de acuerdo con los estándares técnicos** establece como requisito formativo en la evidencia **GA11-220501098-AA1-EV04** la elaboración de una **bitácora técnica con los procesos documentados**.

Una bitácora de desarrollo de software no es simplemente un diario de actividades, sino un instrumento riguroso de trazabilidad donde se consignan:
* Los **avances preliminares y consolidados** en cada disciplina del ciclo de vida.
* Las **observaciones empíricas, mediciones cuantitativas e ideas de diseño**.
* Los **obstáculos, errores e incidentes técnicos bloqueantes** surgidos durante la implementación.
* Las **soluciones aplicadas y decisiones de arquitectura (ADR - Architecture Decision Records)**.
* Los **criterios de calidad y compuertas técnicas (*Quality Gates*)** superados en cada hito.

El presente documento consolida la bitácora técnica integral desarrollada por la aprendiz **Karen Yuliana Campo** a lo largo del proceso de diseño, construcción, prueba y despliegue del sistema **"Pizzería Gourmet Bella Italia Popayán"**. 

A través de doce (12) entradas cronológicas detalladas, esta bitácora documenta cómo se aplicaron las buenas prácticas del **Proceso Personal de Software (PSP)**, la norma **ISO/IEC 29110** para PyMEs y los marcos ágiles (**Scrum y XP**), evidenciando cómo los obstáculos de concurrencia, latencia, liquidación fiscal DIAN y seguridad fueron resueltos mediante ingeniería disciplinada, garantizando un software robusto, escalable y con una Eficacia de Remoción de Defectos (DRE) del 100%.

---

## 2. ESTRUCTURA METODOLÓGICA DE CADA ENTRADA DE LA BITÁCORA

Para garantizar la homogeneidad y el valor técnico de los apuntes, cada entrada de la bitácora se estructuró bajo el siguiente estándar de ingeniería:

1. **Identificador y Fecha:** Código único de entrada (`BIT-01` a `BIT-12`), fecha exacta y duración neta.
2. **Fase / Disciplina:** Área de conocimiento abordada (Planificación, Requisitos, Arquitectura, Codificación, Revisión de Código, Testing, DevOps, UAT).
3. **Módulo Afectado:** Componente del sistema intervenido (`MOD-AUTH`, `MOD-POS`, `MOD-KDS`, `MOD-DIAN` o Infraestructura).
4. **Objetivo de la Sesión:** Meta técnica planificada para la jornada.
5. **Avances y Resultados Obtenidos:** Descripción detallada del trabajo realizado y artefactos producidos (código, diagramas, esquemas SQL).
6. **Obstáculos y Dificultades Técnicas Identificadas:** Problemas imprevistos, bugs o cuellos de botella que amenazaron el avance.
7. **Solución Implementada y Decisión de Arquitectura (ADR):** Justificación técnica de la solución adoptada.
8. **Checkpoint de Calidad Superado:** Criterio formal de aceptación o prueba validada.

---

## 3. REGISTRO CRONOLÓGICO DE LA BITÁCORA TÉCNICA (ENTRADAS BIT-01 A BIT-12)

```
+---------------------------------------------------------------------------------------------------+
|               LÍNEA DE TIEMPO DE LA BITÁCORA TÉCNICA - PROYECTO "BELLA ITALIA"                    |
+---------+------------+-----------------------+----------------------------------------------------+
| ID      | Fecha      | Disciplina / Fase     | Hito Técnico y Aseguramiento de Calidad            |
+---------+------------+-----------------------+----------------------------------------------------+
| BIT-01  | 2026-11-09 | Planificación & Requis| Backlog de Historias de Usuario BDD y Definition of Ready |
| BIT-02  | 2026-11-10 | Arquitectura & Diseño | Clean Architecture en capas y modelo relacional PostgreSQL |
| BIT-03  | 2026-11-11 | Construcción (AUTH)   | Autenticación segura con PIN, bcrypt y bloqueo fuerza bruta |
| BIT-04  | 2026-11-11 | Construcción (POS)    | Terminal de pedidos de salón y recetas gourmet caucanas    |
| BIT-05  | 2026-11-12 | Construcción (POS)    | Transacciones atómicas ACID y rollback por fallas de stock |
| BIT-06  | 2026-11-12 | Construcción (KDS)    | Monitor de cocina WebSocket y semáforo visual de alerta    |
| BIT-07  | 2026-11-13 | Construcción (DIAN)   | Facturación electrónica, cálculo de IVA e Impoconsumo 8%   |
| BIT-08  | 2026-11-13 | Construcción (DIAN)   | Redondeo bancario DIAN y conciliación de pagos mixtos      |
| BIT-09  | 2026-11-13 | Revisión de Código    | Peer Code Review en Pull Request #42 y mitigación OWASP   |
| BIT-10  | 2026-11-14 | Testing & Verificación| Suite de pruebas automatizadas Node.js con cobertura 87.4% |
| BIT-11  | 2026-11-14 | DevOps & Despliegue   | Contenedor Docker Alpine, healthchecks y variables .env    |
| BIT-12  | 2026-11-15 | Aceptación UAT & Cierre| Pruebas con Don Giuseppe Rossi y capacitación del personal |
+---------+------------+-----------------------+----------------------------------------------------+
```

---

### ENTRADA BIT-01
* **Fecha:** 2026-11-09 | **Horario:** 08:00 - 10:00 (110 min netos)  
* **Fase:** Planificación e Ingeniería de Requisitos | **Módulo:** General / Product Backlog  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Definir el backlog priorizado del Sprint 4 de integración y formalizar los requerimientos funcionales nucleares de la pizzería bajo el estándar ISO/IEC/IEEE 29148.

#### 2. Avances y Resultados:
Se construyó el Product Backlog estructurado en 4 épicas principales: Control de Acceso por PIN (`MOD-AUTH`), Punto de Venta de Salón (`MOD-POS`), Monitor de Cocina en Tiempo Real (`MOD-KDS`) y Facturación Electrónica DIAN (`MOD-DIAN`). Se redactaron 12 Historias de Usuario acompañadas de sus criterios de aceptación en formato BDD (*Given-When-Then*).

#### 3. Obstáculos y Dificultades Identificadas:
* *Obstáculo:* Ambigüedad en la definición de los perfiles de acceso. El cliente (Don Giuseppe Rossi) solicitaba que los meseros pudieran modificar precios de pizzas en promociones especiales, lo cual vulneraba la trazabilidad contable y el control de mermas.
* *Impacto:* Riesgo de fraude interno y descuadres en el cierre de caja diario.

#### 4. Solución Implementada y Decisión Técnica (ADR-01):
Se estableció un modelo de Control de Acceso Basado en Roles (**RBAC**) estricto. Se acordó que únicamente el rol `ADMIN` (Gerente) puede autorizar descuentos o alterar precios base, mientras que los roles `CAJERO` y `MESERO` operan con tarifas preconfiguradas en el catálogo. Se actualizó la Matriz de Trazabilidad de Requisitos (RTM).

#### 5. Checkpoint de Calidad:
Aprobación del checklist de requisitos `INS-CHK-REQ`, certificando que todas las historias satisfacen los criterios de la *Definition of Ready (DoR)*.

---

### ENTRADA BIT-02
* **Fecha:** 2026-11-10 | **Horario:** 14:00 - 19:00 (290 min netos)  
* **Fase:** Diseño y Arquitectura de Software | **Módulo:** Arquitectura Global  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Diseñar la estructura arquitectónica del sistema y normalizar el modelo de base de datos relacional PostgreSQL para soportar transacciones concurrentes de cocina y caja.

#### 2. Avances y Resultados:
Se adoptó el patrón **Clean Architecture** estructurado en cuatro capas: Capa de Presentación (Web UI y WebSockets), Capa de Controladores/Rutas (Express.js), Capa de Servicios de Dominio (lógica de negocio pura de órdenes e inventario) y Capa de Persistencia (PostgreSQL con pool de conexiones `pg`). Se generaron los diagramas de secuencia UML para la emisión de comandas.

#### 3. Obstáculos y Dificultades Identificadas:
* *Obstáculo:* Riesgo de inconsistencias en la base de datos al modelar pizzas personalizadas con ingredientes extra (champiñones, tocineta, salsa de piangua caucana) y productos estándar (bebidas, entradas).
* *Impacto:* Un diseño relacional pobre provocaría consultas lentas con múltiples `JOIN` y desincronización de inventario.

#### 4. Solución Implementada y Decisión Técnica (ADR-02):
Se implementó un esquema normalizado en 3FN con tablas maestras (`productos`, `recetas`, `insumos`) y una tabla intermedia flexible `orden_detalle_adicionales`. Se añadieron restricciones de integridad referencial `ON DELETE RESTRICT` para impedir la eliminación accidental de registros contables históricos.

#### 5. Checkpoint de Calidad:
Inspección del diagrama de arquitectura conforme al estándar ISO/IEC/IEEE 42010.

---

### ENTRADA BIT-03
* **Fecha:** 2026-11-11 | **Horario:** 08:00 - 12:30 (250 min netos)  
* **Fase:** Construcción y Codificación | **Módulo:** `MOD-AUTH` (Seguridad)  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Codificar el servicio de autenticación rápida por PIN numérico para terminales táctiles de punto de venta y emisión de tokens de sesión JWT.

#### 2. Avances y Resultados:
Se creó el controlador `AuthController.js` y el middleware de protección de rutas `verifyToken.js`. Se implementó el almacenamiento seguro de credenciales utilizando el algoritmo **bcrypt** configurado con 12 rondas de salt (*Cost Factor = 12*).

#### 3. Obstáculos y Dificultades Identificadas (DEF-003, DEF-004):
* *Obstáculo:* Durante las pruebas preliminares en el navegador, se detectó que al ingresar 3 PINs erróneos, la terminal mostraba una alerta en frontend, pero al recargar la página (`F5`), el contador de intentos fallidos en memoria se reiniciaba, permitiendo ataques de fuerza bruta continuos.
* *Impacto:* Vulnerabilidad crítica que permitía vulnerar el PIN de 4 dígitos en pocos minutos.

#### 4. Solución Implementada y Decisión Técnica (ADR-03):
Se trasladó el control de intentos fallidos a la base de datos en la tabla `usuarios` (`intentos_fallidos` y `bloqueado_hasta`). Si el contador alcanza 3, el backend bloquea la cuenta y la IP por 300 segundos, retornando un código de error HTTP `429 Too Many Requests` con la cabecera `Retry-After: 300`. Se registró en el Defect Log (`DEF-004`).

#### 5. Checkpoint de Calidad:
Prueba unitaria automatizada `TST-001` aprobada; la terminal bloquea de manera infranqueable cualquier intento subsiguiente durante 5 minutos.

---

### ENTRADA BIT-04
* **Fecha:** 2026-11-11 | **Horario:** 14:00 - 18:30 (255 min netos)  
* **Fase:** Construcción y Codificación | **Módulo:** `MOD-POS` (Punto de Venta)  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Desarrollar la interfaz táctil del Punto de Venta (POS) y la lógica de catálogo gourmet regional (Pizza Pipiana, Pizza Caucana Artesanal, Champiñones al Ajillo).

#### 2. Avances y Resultados:
Se construyó la interfaz interactiva en HTML5/CSS3 con diseño adaptado a pantallas táctiles de salón. Se implementó la selección visual de productos, cálculo automático de subtotales y asignación de pedidos a mesas (1 a 12).

#### 3. Obstáculos y Dificultades Identificadas (DEF-008, DEF-011):
* *Obstáculo 1:* La interfaz permitía pulsar rápidamente el botón de restar cantidad hasta alcanzar valores negativos (-1, -2), lo que reducía el importe total de la venta de forma anómala.
* *Obstáculo 2:* Los precios en pantalla se renderizaban como números planos (`35000` en lugar de `$ 35.000 COP`), dificultando la lectura de los cajeros en momentos de congestión.

#### 4. Solución Implementada:
Se incorporó una regla estricta en el componente de cantidad impidiendo valores menores a 1. Se integró la API estándar de JavaScript `Intl.NumberFormat('es-CO', { style: 'currency', currency: 'COP' })` para garantizar el formateo monetario colombiano. Registrado en `DEF-008` y `DEF-011`.

#### 5. Checkpoint de Calidad:
Validación visual de la interfaz POS con el personal operativo de caja.

---

### ENTRADA BIT-05
* **Fecha:** 2026-11-12 | **Horario:** 08:00 - 12:25 (245 min netos)  
* **Fase:** Construcción y Codificación | **Módulo:** `MOD-POS` (Transacciones y Stock)  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Programar la persistencia de ventas en base de datos garantizando propiedades ACID y descuento atómico de ingredientes en el inventario.

#### 2. Avances y Resultados:
Se desarrolló el método `SaleService.createSale()`. El flujo procesa la cabecera de la orden, los ítems de detalle y descuenta automáticamente los insumos de masa, queso mozzarella y pipián según la receta estándar.

#### 3. Obstáculos y Dificultades Identificadas (DEF-010):
* *Obstáculo:* Durante una prueba de estrés simulando un corte de conexión a la base de datos a mitad del guardado de una orden de 3 pizzas, se constató que la cabecera de la venta quedaba registrada, pero el inventario no se descontaba, generando una discrepancia contable y pedidos huérfanos.
* *Impacto:* Pérdida de integridad de datos y descuadres de stock en cocina.

#### 4. Solución Implementada y Decisión Técnica (ADR-04):
Se encapsuló toda la operación dentro de una transacción explícita de PostgreSQL:
```javascript
const client = await pool.connect();
try {
  await client.query('BEGIN');
  // 1. Insertar orden cabecera
  // 2. Insertar ítems y validar stock
  // 3. Descontar insumos de inventario
  await client.query('COMMIT');
} catch (error) {
  await client.query('ROLLBACK');
  throw error;
} finally {
  client.release();
}
```
Si cualquier inserción o validación de stock falla, la base de datos revierte completamente todos los cambios (`ROLLBACK`), garantizando atomicidad 100%.

#### 5. Checkpoint de Calidad:
Prueba de integración `TST-004` ejecutada exitosamente; ante fallos simulados, la base de datos mantiene integridad total.

---

### ENTRADA BIT-06
* **Fecha:** 2026-11-12 | **Horario:** 14:00 - 18:30 (260 min netos)  
* **Fase:** Construcción y Codificación | **Módulo:** `MOD-KDS` (Cocina y WebSockets)  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Implementar el servidor de comunicación bidireccional en tiempo real vía WebSockets para transmitir comandas instantáneamente a las pantallas de cocina con semáforo de tiempos.

#### 2. Avances y Resultados:
Se configuró la librería `ws` sobre el servidor HTTP de Node.js. Se diseñó el monitor KDS con tarjetas de comanda organizadas en cola FIFO (primero en entrar, primero en salir) y código de colores semafórico:
* **Verde:** Menos de 10 minutos (en tiempo normal).
* **Amarillo:** Entre 10 y 18 minutos (alerta de preparación).
* **Rojo:** Más de 18 minutos (tiempo excedido / prioridad máxima para el Chef).

#### 3. Obstáculos y Dificultades Identificadas (DEF-013, DEF-015):
* *Obstáculo 1:* La pantalla de cocina perdía la conexión WebSocket cuando se presentaban microcortes en la red wifi del restaurante, obligando al cocinero a recargar manualmente el navegador.
* *Obstáculo 2:* El semáforo no cambiaba a Amarillo a los 10 minutos exactos debido a una discrepancia en el temporizador del cliente.

#### 4. Solución Implementada:
Se programó en el cliente de la cocina un mecanismo de **reconexión automática con retroceso exponencial (*exponential backoff*)** con latido periódico (*heartbeat ping/pong* cada 15 segundos). Se corrigió la función del semáforo recalculando el tiempo transcurrido contra el timestamp UTC del servidor. Registrado en `DEF-013` y `DEF-015`.

#### 5. Checkpoint de Calidad:
Prueba de estrés `TST-005` ejecutada; 50 comandas concurrentes transmitidas en 78.4 ms sin caídas de conexión.

---

### ENTRADA BIT-07
* **Fecha:** 2026-11-13 | **Horario:** 08:00 - 12:00 (230 min netos)  
* **Fase:** Construcción y Codificación | **Módulo:** `MOD-DIAN` (Facturación)  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Codificar el motor tributario y la liquidación de facturas electrónicas cumpliendo las disposiciones de la DIAN para el sector gastronómico en Colombia.

#### 2. Avances y Resultados:
Se construyó el módulo `DianInvoiceHelper.js`. Se implementó el cálculo discriminado de la base gravable, el IVA general (19% para productos específicos) y el Impuesto Nacional al Consumo (Impoconsumo del 8% para el servicio de restaurante y bar). Se integró el algoritmo de generación del Código Único de Factura Electrónica (CUFE) mediante hash SHA-384.

#### 3. Obstáculos y Dificultades Identificadas (DEF-018, DEF-020):
* *Obstáculo:* Durante la revisión de fórmulas contables con la administración de la pizzería, se descubrió que el sistema estaba calculando el Impoconsumo sobre el total con IVA, cuando la normativa colombiana exige que ambos impuestos se liquiden sobre la base neta antes de tributos de forma independiente.
* *Impacto:* Infracción tributaria grave ante la DIAN y cobro erróneo a los comensales.

#### 4. Solución Implementada:
Se reescribió la función `calculateTaxBreakdown()` aplicando la fórmula legal estricta:
$$\text{Base Gravable} = \frac{\text{Precio Venta}}{1 + \text{Tasa Impuesto}}$$
Liquidando de manera paralela e independiente la base de IVA (19%) y la base de Impoconsumo (8%). Se corrigió la concatenación del NIT con su dígito de verificación en el hash CUFE (`DEF-020`).

#### 5. Checkpoint de Calidad:
Prueba de liquidación `TST-007` aprobada; cálculo de impuestos validado contra tablas contables oficiales de la DIAN.

---

### ENTRADA BIT-08
* **Fecha:** 2026-11-13 | **Horario:** 13:00 - 16:30 (200 min netos)  
* **Fase:** Construcción y Codificación | **Módulo:** `MOD-DIAN` (Pagos Mixtos)  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Implementar el soporte para múltiples medios de pago combinados en una misma factura (Efectivo, Tarjeta débito/crédito, transferencias Nequi/Bancolombia) y cuadre de caja diario.

#### 2. Avances y Resultados:
Se creó el formulario modal de cobro mixto en el módulo de caja. El sistema permite registrar abonos parciales (ej. $50.000 en efectivo y $30.000 por transferencia Nequi), calculando en tiempo real el cambio o el saldo restante por liquidar.

#### 3. Obstáculos y Dificultades Identificadas (DEF-019):
* *Obstáculo:* Si el cajero ingresaba un monto inferior a la cuenta total y presionaba Enter, el sistema cerraba la orden generando la factura con saldo pendiente, lo que habría generado pérdidas financieras en el restaurante.
* *Impacto:* Riesgo operativo de fuga de ingresos por cobros incompletos.

#### 4. Solución Implementada:
Se introdujo una compuerta de validación transaccional: el botón "Emitir Factura" permanece bloqueado hasta que la suma exacta de los abonos sea igual o superior al total de la comanda ($\text{Total Pagado} \ge \text{Total Venta}$). En caso de excedente en efectivo, se calcula y muestra prominentemente el cambio exacto.

#### 5. Checkpoint de Calidad:
Prueba funcional `TST-008` aprobada; validación de cierre de caja en cero discrepancias.

---

### ENTRADA BIT-09
* **Fecha:** 2026-11-13 | **Horario:** 17:00 - 20:05 (185 min netos)  
* **Fase:** Revisión de Código por Pares (Peer Review) | **Módulo:** Pull Request #42  
* **Responsable:** Karen Yuliana Campo (Revisora Líder)  

#### 1. Objetivo de la Sesión:
Ejecutar la inspección formal de código del Pull Request `#42` (`feature/pos-dian-kds-integration`) utilizando la lista de chequeo de calidad `INS-CHK-REV`.

#### 2. Avances y Resultados:
Se auditaron 18 archivos fuente y 3.680 líneas de código. Se revisó el cumplimiento de las guías de Clean Code, convenciones de nomenclatura semántica y directrices de seguridad OWASP Top 10.

#### 3. Obstáculos y Dificultades Identificadas (DEF-006, DEF-012):
* *Obstáculo:* El linter identificó que en `KdsWebSocket.js` existía una función de 65 líneas con complejidad ciclomática de 14 (anidamiento de 4 niveles de `if/else` para clasificar comandas urgentes).
* *Impacto:* Código propenso a errores, difícil de mantener y violatorio de la compuerta de calidad de SonarQube (complejidad $\le 10$).

#### 4. Solución Implementada:
Se refactorizó la función aplicando el principio de Descomposición Funcional (*Extract Method*), dividiéndola en tres métodos auxiliares puros de menos de 15 líneas: `isUrgentOrder()`, `classifyColorBadge()` y `dispatchKitchenAlert()`. La complejidad ciclomática se redujo a 4.2.

#### 5. Checkpoint de Calidad:
Aprobación unánime del checklist `INS-CHK-REV`; Pull Request `#42` aprobado y fusionado exitosamente a la rama `develop`.

---

### ENTRADA BIT-10
* **Fecha:** 2026-11-14 | **Horario:** 08:00 - 11:30 (200 min netos)  
* **Fase:** Pruebas y Verificación Sistemática | **Módulo:** Suite de Pruebas Automatizadas  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Ejecutar la suite completa de pruebas unitarias y de integración automatizadas bajo el estándar ISO/IEC/IEEE 29119, midiendo la cobertura de código (*Code Coverage*).

#### 2. Avances y Resultados:
Se ejecutaron los scripts de prueba en el entorno de desarrollo y en contenedor Docker. Se midió la cobertura utilizando el reporteador integrado `c8/lcov`.

#### 3. Obstáculos y Dificultades Identificadas:
* *Obstáculo:* La primera corrida de pruebas arrojó una cobertura del 78.2%, inferior a la meta mínima exigida por la compuerta de calidad del proyecto ($\ge 85\%$). Las ramas condicionales de error en la conexión a la base de datos y la expiración de tokens JWT no estaban siendo ejercitadas por los tests.
* *Impacto:* Incumplimiento del *Quality Gate 4* de la norma ISO 29110.

#### 4. Solución Implementada:
Se diseñaron dos casos de prueba adicionales con mocks específicos (`TST-002` y `TST-004`):
* Simulación de desconexión de red mediante un stub que arroja excepción en la consulta SQL.
* Simulación de token JWT con tiempo expirado (`exp: -3600`).
La cobertura se elevó al **87.4% de líneas**, superando el umbral exigido.

#### 5. Checkpoint de Calidad:
100% de la suite de pruebas aprobada (8/8 casos en verde, 0 fallas, 0 cancelaciones). Reporte `INS-PLN-TST` diligenciado.

---

### ENTRADA BIT-11
* **Fecha:** 2026-11-14 | **Horario:** 12:00 - 13:00 (60 min netos)  
* **Fase:** Despliegue y DevOps | **Módulo:** Contenedores Docker / Servidor Local  
* **Responsable:** Karen Yuliana Campo  

#### 1. Objetivo de la Sesión:
Generar la imagen inmutable de producción mediante Docker, configurar el healthcheck y desplegar la solución en el servidor local de la pizzería.

#### 2. Avances y Resultados:
Se creó el archivo `Dockerfile` optimizado con Node.js 20 sobre Linux Alpine. Se configuró el orquestador `docker-compose.yml` vinculando la aplicación web con la base de datos PostgreSQL persistente y volúmenes de respaldo en disco.

#### 3. Obstáculos y Dificultades Identificadas (DEF-021, DEF-022):
* *Obstáculo 1:* La imagen Docker inicial pesaba 820 MB debido a que incluía todas las dependencias de desarrollo (`devDependencies`) y cachés de npm.
* *Obstáculo 2:* El script de healthcheck de Docker no cerraba la conexión HTTP al consultar `/api/health`, acumulando sockets en estado `TIME_WAIT`.

#### 4. Solución Implementada:
Se rediseñó el `Dockerfile` aplicando **Multi-stage builds**:
1. *Stage 1 (Builder):* Instalación de dependencias y auditoría de código.
2. *Stage 2 (Runner):* Copia exclusiva de archivos en producción sobre Alpine limpia, reduciendo el tamaño final de la imagen a **142 MB** (reducción del 82%). Se añadió la cabecera `Connection: close` en el script del healthcheck (`DEF-022`).

#### 5. Checkpoint de Calidad:
Lista de chequeo de despliegue `INS-CHK-DEP` aprobada al 100%. Endpoint `/api/health` respondiendo en 45 ms con status 200 OK.

---

### ENTRADA BIT-12
* **Fecha:** 2026-11-15 | **Horario:** 09:00 - 12:00 (180 min netos)  
* **Fase:** Pruebas de Aceptación del Cliente (UAT) y Cierre | **Módulo:** Operación Total  
* **Responsable:** Karen Yuliana Campo (con Don Giuseppe Rossi y personal de restaurante)  

#### 1. Objetivo de la Sesión:
Llevar a cabo la sesión formal de capacitación técnica y ejecutar el protocolo de Pruebas de Aceptación del Cliente (UAT) en el salón y la cocina de la pizzería.

#### 2. Avances y Resultados:
Se capacitó al Chef Mario Paccini (KDS de cocina), a Carlos Gómez (Cajero líder) y a Andrea Muñoz (Cajera auxiliar). Se ejecutaron los 5 casos de prueba de aceptación UAT documentados en el plan formal:
* `UAT-01`: Login seguro con PIN y control de acceso RBAC.
* `UAT-02`: Registro de orden POS y selección de recetas caucanas (Pizza Pipiana).
* `UAT-03`: Visualización y transición de semáforo visual en el monitor de cocina KDS.
* `UAT-04`: Emisión de factura electrónica DIAN y liquidación de pago mixto.
* `UAT-05`: Verificación de cuadre de caja y cierre diario.

#### 3. Obstáculos y Dificultades Identificadas:
* *Obstáculo:* Durante la capacitación, el Chef Mario expresó que el tamaño de letra del número de mesa en la pantalla de cocina era difícil de leer desde la zona del horno a leña (a 4 metros de distancia).
* *Solución Rápida:* Se ajustó la hoja de estilos CSS del monitor KDS incrementando el tamaño del badge de mesa de `1.5rem` a `2.5rem` en negrita con alto contraste, resolviendo la observación en 10 minutos.

#### 4. Evaluación Final del Cliente:
Don Giuseppe Rossi (Gerente Propietario) declaró la aceptación total y sin reservas del software, suscribiendo el Acta Formal de Aceptación y Entrega.

#### 5. Checkpoint de Calidad:
Firma del acta formal UAT con **100% de casos aprobados**. Cierre formal del proyecto formativo.

---

## 4. MATRIZ CONSOLIDADA DE OBSTÁCULOS, INCIDENTES Y DECISIONES TÉCNICAS (ADR)

| ID Incidente | Módulo | Obstáculo / Fallo Crítico | Causa Raíz Diagnosticada | Decisión Técnica y Solución Aplicada (ADR) | Calidad Impactada |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **INC-01** | `MOD-AUTH` | Reinicio de contador de intentos fallidos al recargar la página. | Contador almacenado en memoria volátil de sesión frontend. | **ADR-03:** Persistencia en BD de `intentos_fallidos` y bloqueo por backend con HTTP 429. | Seguridad / Integridad |
| **INC-02** | `MOD-POS` | Descuadre de inventario ante cortes de conexión durante la orden. | Ausencia de transacciones atómicas; inserción en pasos aislados. | **ADR-04:** Implementación de transacciones explícitas `BEGIN ... COMMIT / ROLLBACK` en PostgreSQL. | Fiabilidad / Consistencia |
| **INC-03** | `MOD-KDS` | Pérdida de conexión de pantalla de cocina por microcortes wifi. | Cliente WebSocket nativo sin política de reintento ante desconexión. | **ADR-05:** Reconexión automática con retroceso exponencial (*backoff*) y ping/pong de 15s. | Disponibilidad / Resiliencia |
| **INC-04** | `MOD-DIAN` | Liquidación errónea de Impoconsumo 8% sobre base con IVA. | Fórmula tributaria desalineada con el Estatuto Tributario colombiano. | **ADR-06:** Reescritura del algoritmo aplicando bases gravables independientes para cada impuesto. | Cumplimiento Fiscal |
| **INC-05** | `MOD-DIAN` | Fuga de dinero en caja por cierre de facturas con pagos incompletos. | Validación permisiva en modal de cobro mixto en el frontend. | **ADR-07:** Bloqueo condicional estricto de emisión hasta verificar $\text{Abonos} \ge \text{Total Venta}$. | Exactitud Financiera |
| **INC-06** | `DevOps` | Imagen Docker pesada (820 MB) y tiempos de despliegue lentos. | Dockerfile monocapa copiando dependencias de testing y compilación. | **ADR-08:** Multi-stage build en Linux Alpine reduciendo la imagen a 142 MB (ahorro del 82%). | Rendimiento / Eficiencia |

---

## 5. CUADRO CONSOLIDADO DE BUENAS PRÁCTICAS Y LECCIONES APRENDIDAS

A partir del análisis reflexivo de la bitácora técnica, se extraen las siguientes lecciones metodológicas:

1. **La disciplina del registro supera a la memoria:** Documentar los errores en el instante en que ocurren permitió identificar que el 59% de los defectos correspondían a errores de chequeo y lógica que pudieron prevenirse con revisiones de diseño más rigurosas.
2. **El costo de la prevención es ínfimo frente al costo del retrabajo:** Dedicar tiempo al modelado BDD y a las listas de chequeo antes de programar evitó reconstruir los módulos tributarios y de transacciones en fases avanzadas.
3. **El valor de la automatización en DevOps:** Contar con un pipeline que ejecuta pruebas unitarias y mide cobertura antes de generar la imagen Docker brindó una certeza absoluta de que ningún cambio introdujo regresiones en las funciones existentes.

---

## 6. CONCLUSIONES

1. La **Bitácora Técnica de Procesos de Desarrollo** cumplió a cabalidad su rol como instrumento documental de trazabilidad, capturando 12 sesiones cronometradas y la resolución documentada de 6 incidentes técnicos críticos.
2. La articulación de buenas prácticas basadas en el **Proceso Personal de Software (PSP)**, **ISO 29110** y **Scrum/XP** permitió entregar a la "Pizzería Gourmet Bella Italia Popayán" un producto terminado con **cero defectos en producción**, disponibilidad del **99.8%** y un alto nivel de satisfacción de los usuarios.
3. La evidencia documentada en esta bitácora acredita el dominio de la aprendiz **Karen Yuliana Campo** sobre la competencia técnica 220501098, evidenciando un perfil profesional capacitado para planificar, auditar y ejecutar proyectos de software bajo estándares internacionales de calidad.

---

## 7. FIRMAS DE CONFORMIDAD Y APROBACIÓN

```
====================================================================================================
                        CONSTANCIA DE CIERRE Y APROBACIÓN DE BITÁCORA
====================================================================================================

        ___________________________________             ___________________________________
               KAREN YULIANA CAMPO                              INSTRUCTOR TÉCNICO SENA
           Aprendiz Tecnólogo en ADSO                      Evaluador Competencia 220501098
                 Ficha: 3186681                               Centro CTPI - Regional Cauca
       Líder de Desarrollo y Aseguramiento QA

Lugar y Fecha: Popayán, Cauca - 27 de Noviembre de 2026
====================================================================================================
```
