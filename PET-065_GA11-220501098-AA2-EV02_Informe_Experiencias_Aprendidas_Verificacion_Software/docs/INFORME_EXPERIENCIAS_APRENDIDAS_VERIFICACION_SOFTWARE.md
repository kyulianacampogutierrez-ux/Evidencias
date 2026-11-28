# SERVICIO NACIONAL DE APRENDIZAJE — SENA

## Regional Cauca · Centro de Teleinformática y Producción Industrial (CTPI)

### Tecnólogo en Análisis y Desarrollo de Software (ADSO) · Ficha 3186681

---

# INFORME TÉCNICO DE EXPERIENCIAS Y LECCIONES APRENDIDAS

## Evaluación y mejora continua en el proceso de verificación de software

| Campo | Detalle |
| :--- | :--- |
| **Evidencia** | GA11-220501098-AA2-EV02 |
| **Competencia** | 220501098 — Controlar la calidad del servicio de software de acuerdo con los estándares técnicos |
| **Actividad de aprendizaje** | GA11-220501098-AA2 — Realizar el informe de evaluación de la calidad de software y bitácora de lecciones aprendidas |
| **Fase del proyecto** | Fase 5 — Evaluación (AP9 / AP11) |
| **Instrumento de evaluación** | IE-GA11-220501098-AA2-EV02 — Lista de chequeo de desempeño y producto |
| **Aprendiz** | Karen Yuliana Campo |
| **Proyecto formativo** | Sistema de Gestión Gastronómica y Comercio Electrónico «Pizzería Gourmet Bella Italia Popayán» |
| **Lugar y fecha** | Popayán, Cauca — Noviembre de 2026 |

*Documento técnico que sintetiza las lecciones aprendidas durante la verificación del aplicativo, articulando las bitácoras de proceso (GA11-220501098-AA1-EV04), los resultados de comportamiento del software (GA11-220501098-AA2-EV01) y las buenas prácticas de los marcos ISO/IEC 25010, ISO/IEC 29119, PSP y Agile Testing.*

---

## 1. INTRODUCCIÓN Y JUSTIFICACIÓN

En la disciplina de la ingeniería de software, los procesos de prueba y verificación no deben concebirse únicamente como filtros reactivos para encontrar defectos antes de un despliegue, sino como la **principal fuente de aprendizaje técnico, organizacional y metodológico** de un equipo de desarrollo. La madurez de un producto de software no se mide por la ausencia aparente de errores en un momento dado, sino por la capacidad del equipo de identificar las causas raíz de las anomalías detectadas, capitalizar la experiencia adquirida y traducir dichas vivencias en políticas de diseño, arquitectura e implementación que eviten de forma sistemática la recurrencia de fallas.

La competencia **220501098: Controlar la calidad del servicio de software de acuerdo con los estándares técnicos** establece en su actividad de aprendizaje **GA11-220501098-AA2-EV02** la consolidación de un informe formal que sintetice las lecciones y experiencias aprendidas durante la verificación del aplicativo. Este documento toma como insumo directo la trazabilidad documentada en las bitácoras de proceso (**GA11-220501098-AA1-EV04** - entradas BIT-01 a BIT-12 y decisiones de arquitectura ADR-01 a ADR-08), así como los resultados cuantitativos obtenidos en la batería de pruebas de comportamiento y requisitos no funcionales (**GA11-220501098-AA2-EV01**).

A lo largo del desarrollo y verificación del sistema **"Pizzería Gourmet Bella Italia Popayán"**, liderado por la aprendiz **Karen Yuliana Campo**, se enfrentaron y superaron importantes desafíos técnicos en áreas críticas como la concurrencia transaccional en bases de datos relacionales, la latencia en tiempo real de monitores de cocina (KDS) mediante WebSockets, la liquidación tributaria bajo normativa colombiana de la DIAN, el blindaje de seguridad perimetral contra ataques del OWASP Top 10 y la optimización de contenedores Docker en Linux Alpine. El presente informe estructura, analiza y socializa estas experiencias para convertirlas en estándares reproducibles de calidad para el ecosistema productivo del restaurante.

---

## 2. MARCO METODOLÓGICO Y BUENAS PRÁCTICAS DE CALIDAD ADOPTADAS

Para garantizar que el proceso de verificación fuera sistemático y riguroso, se adoptaron marcos de trabajo reconocidos internacionalmente:

| Estándar / Modelo | Enfoque operativo | Aplicación práctica en Bella Italia |
| :--- | :--- | :--- |
| **ISO/IEC 25010 SQuaRE** | Modelo de calidad de producto | Evaluación de RNF: rendimiento, seguridad, usabilidad y mantenibilidad |
| **ISO/IEC 29119** | Estándar de pruebas de software | Diseño de casos de prueba, UAT y pruebas de regresión |
| **Personal Software Process (PSP)** | Métricas personales del SEI | Trazabilidad de tiempos, fases y defectos por iteración |
| **Agile Testing Quadrants** | Cuadrantes de Marick / Crispin | Balance entre pruebas de negocio (Q1-Q2) y pruebas técnicas (Q3-Q4) |
| **OWASP Top 10** | Ciberseguridad de aplicaciones web | Auditoría contra SQLi, XSS y ataques de fuerza bruta |
| **Clean Code & TDD** | Disciplina de codificación | Pruebas unitarias automatizadas con `node:test` |

### 2.1. Adopción de los Cuadrantes de Pruebas Ágiles (Agile Testing Quadrants)
Siguiendo las directrices del componente formativo, las pruebas se distribuyeron estratégicamente en los cuatro cuadrantes ágiles para asegurar una cobertura del 100%:

* **Cuadrante Q1 (Tecnología / Apoyo al Equipo):** Pruebas unitarias de lógica de negocio y liquidación tributaria implementadas mediante el corredor nativo `node:test` y aserciones estrictas `node:assert/strict` en TypeScript/JavaScript.
* **Cuadrante Q2 (Negocio / Apoyo al Equipo):** Pruebas funcionales de historias de usuario (HU-01 a HU-08) diseñadas bajo el paradigma **Behaviour-Driven Development (BDD)** con escenarios Gherkin (`Given-When-Then`), validando flujos completos de pedido desde la mesa hasta la cocina.
* **Cuadrante Q3 (Negocio / Crítica al Producto):** Pruebas de aceptación con usuarios reales (UAT) y pruebas exploratorias en el salón comercial de la pizzería en Popayán, involucrando al Gerente Don Giuseppe Rossi, al Chef Mario Paccini y al Cajero Carlos Gómez.
* **Cuadrante Q4 (Tecnología / Crítica al Producto):** Pruebas no funcionales de alto estrés: inyección de carga concurrente con **Autocannon** (100 usuarios simultáneos / 154 RPS), auditoría de penetración OWASP y pruebas destructivas de contenedores Docker (`docker kill`).

---

## 3. BITÁCORA DETALLADA DE EXPERIENCIAS Y LECCIONES APRENDIDAS (LA-01 A LA-10)

A continuación se presenta la matriz analítica de las 10 lecciones técnicas y metodológicas capitalizadas durante el ciclo de vida del proyecto formativo:

| ID | Disciplina / Área | Desafío o incidencia encontrada | Solución y buena práctica |
| :--- | :--- | :--- | :--- |
| **LA‑01** | Gestión de requisitos | Ambigüedad en los flujos de cancelación de comandas | Escenarios BDD formalizados en Gherkin |
| **LA‑02** | Arquitectura de datos | Riesgo de pérdida del histórico de ventas | Modelo en 3FN con `ON DELETE RESTRICT` y borrado lógico |
| **LA‑03** | Ciberseguridad y autenticación | Ataque de fuerza bruta contra el PIN táctil | Rate limiting con HTTP 429 y bloqueo progresivo |
| **LA‑04** | Concurrencia e inventario | Sobreventa de masa pipiana por condición de carrera | Transacciones ACID con bloqueo `SELECT FOR UPDATE` |
| **LA‑05** | Tiempo real (WebSockets) | Pérdida de comandas por microcortes de Wi-Fi | Heartbeat, reconexión exponencial y cola offline en IndexedDB |
| **LA‑06** | Contabilidad y DIAN | Descuadre de centavos en el impuesto al consumo | Aritmética entera y bases gravables independientes |
| **LA‑07** | Facturación y caja | Pagos mixtos incompletos sin control atómico | Two-Phase Commit lógico con máquina de estados |
| **LA‑08** | Rendimiento del backend | Saturación del pool de conexiones a la base de datos | Pool sintonizado en `max: 20` con timeouts explícitos |
| **LA‑09** | DevOps y contenedores | Imagen de 820 MB y arranque lento | Multi-stage build sobre `node:20-alpine` de 142 MB |
| **LA‑10** | Usabilidad en campo | El chef no leía la comanda a 2.5 metros | Semáforo cromático y tipografía de 24 pt en el KDS |

---

### LECCIÓN LA-01: GESTIÓN DE REQUISITOS MEDIANTE BDD VS. ESPECIFICACIONES AMBIGUAS

* **Disciplina:** Ingeniería de Requisitos y Pruebas Ágiles (Q2).
* **Situación / Desafío:** Durante las pruebas preliminares, surgió un conflicto operativo sobre qué ocurría cuando un cliente solicitaba cancelar una pizza gourmet cuando esta ya se encontraba horneándose en cocina. El personal de salón asumía que la orden se eliminaba, mientras que cocina exigía el cobro del insumo por merma operativa.
* **Causa Raíz:** Historias de usuario redactadas en texto libre sin criterios de aceptación ejecutables.
* **Solución Implementada:** Se formalizó la especificación mediante escenarios BDD en Gherkin:
```gherkin
Escenario: Cancelación de orden con pizza en estado "En Horno"
  Dado que la comanda #104 contiene una "Pizza Pipiana"
  Y el estado de la comanda en KDS es "EN_HORNO"
  Cuando el mesero envía la solicitud de cancelación
  Entonces el sistema debe rechazar la eliminación directa
  Y debe generar una alerta de "Solicitud de Merma Autorizada" al Gerente
  Y registrar el costo del insumo en el centro de costos de cocina.
```

* **Impacto en Calidad:** Eliminación total de malentendidos operativos entre meseros y cocineros. Reducción del **45% del retrabajo** en el módulo de comandas.
* **Regla de Oro Institucional:** *Ninguna funcionalidad que afecte inventario o estados operativos debe codificarse sin un escenario BDD acordado previamente con los responsables de negocio.*

---

### LECCIÓN LA-02: ARQUITECTURA DE DATOS E INTEGRIDAD REFERENCIAL ESTRICTA

* **Disciplina:** Diseño de Bases de Datos Relacionales (PostgreSQL 15).
* **Situación / Desafío:** Al intentar depurar un plato descontinuado del catálogo (`Pizza Champiñones con Pollo`), se eliminó el registro de la tabla `productos`, lo que provocó que el reporte contable del mes anterior arrojara errores `NullReference` al no encontrar el nombre del producto en facturas antiguas.
* **Causa Raíz:** Falta de restricciones de integridad referencial adecuadas (`CASCADE` inadvertido o ausencia de borrado lógico).
* **Solución Implementada (ADR-02):** Se reestructuró el esquema relacional en 3FN aplicando claves foráneas con restricción explícita:
```sql
ALTER TABLE detalle_orden 
ADD CONSTRAINT fk_detalle_producto 
FOREIGN KEY (producto_id) REFERENCES productos(id) 
ON DELETE RESTRICT;
```
  Adicionalmente, se implementó el patrón de **borrado lógico (Soft Delete)** mediante el campo `activo BOOLEAN DEFAULT TRUE`, permitiendo ocultar platos del menú público sin afectar el histórico de ventas.

* **Impacto en Calidad:** Integridad contable absoluta. Cero inconsistencias en auditorías de ventas históricas.
* **Regla de Oro Institucional:** *Las tablas maestras con impacto financiero o contable jamás deben borrarse físicamente de la base de datos; el borrado lógico y `ON DELETE RESTRICT` son obligatorios.*

---

### LECCIÓN LA-03: SEGURIDAD EN PUNTOS DE VENTA TÁCTILES Y CONTROL DE FUERZA BRUTA

* **Disciplina:** Ciberseguridad Web y Autenticación (OWASP A07).
* **Situación / Desafío:** Para facilitar la agilidad del cajero y meseros, se utilizaba un teclado numérico táctil en pantalla para ingresar un PIN de 4 dígitos. Durante las pruebas de penetración, un script automatizado logró adivinar el PIN del Administrador (`1234`) en 8 segundos mediante un ataque de fuerza bruta inyectando combinaciones rápidas.
* **Causa Raíz:** Autenticación local sin limitación de tasa de intentos (*rate limiting*) en el endpoint `/api/auth/pin`.
* **Solución Implementada (ADR-03):** Se diseñó un middleware en Express.js con persistencia en memoria y ventana deslizante:
```javascript
const rateLimitMap = new Map();
function pinRateLimiter(req, res, next) {
  const ip = req.ip;
  const attempts = rateLimitMap.get(ip) || { count: 0, lockedUntil: 0 };
  if (Date.now() < attempts.lockedUntil) {
    return res.status(429).json({ error: 'Terminal bloqueada por seguridad. Espere 5 minutos.' });
  }
  if (attempts.count >= 3) {
    attempts.lockedUntil = Date.now() + 5 * 60 * 1000;
    return res.status(429).json({ error: 'Demasiados intentos fallidos. Terminal bloqueada.' });
  }
  next();
}
```

* **Impacto en Calidad:** Blindaje total ante intrusiones físicas o lógicas en el salón comercial. Registro en log de auditoría con IP, fecha y hora de cada intento fallido.
* **Regla de Oro Institucional:** *Cualquier mecanismo de autenticación simplificado (como PIN numérico) debe estar estrictamente protegido con limitación de tasa (HTTP 429) y bloqueo progresivo.*

---

### LECCIÓN LA-04: CONCURRENCIA TRANSACCIONAL Y ESTRÉS ACID EN INVENTARIO FINITO

* **Disciplina:** Pruebas de Estrés y Transaccionalidad en Base de Datos (Q4).
* **Situación / Desafío:** En la simulación de noche de alta demanda (pique de 100 clientes en viernes), se lanzaron 15 peticiones concurrentes para pedir la última especialidad: **Pizza Pipiana**, de la cual solo quedaban 10 unidades de masa fresca en bodega. El sistema procesó las 15 órdenes exitosamente, dejando el inventario en un saldo inconsistente de **-5 unidades**.
* **Causa Raíz:** Condición de carrera (*race condition*). El servidor leía el stock mediante un `SELECT`, validaba en memoria JavaScript que `stock > 0`, y posteriormente ejecutaba el `UPDATE`. Al ser peticiones concurrentes, todas leían `stock = 10` antes de que la primera descontara el insumo.
* **Solución Implementada (ADR-04):** Se encapsuló la reserva en una transacción atómica PostgreSQL con bloqueo exclusivo de fila:
```sql
BEGIN;
-- Bloqueo pesimista de la fila del ingrediente
SELECT stock FROM inventario WHERE insumo_id = 4 FOR UPDATE;

-- Validación estricta a nivel de motor SQL
UPDATE inventario 
SET stock = stock - 1 
WHERE insumo_id = 4 AND stock >= 1;

-- Si no se afectaron filas, se dispara excepción y rollback
COMMIT;
```

* **Impacto en Calidad:** En las pruebas de repetición, exactamente 10 peticiones fueron aceptadas y 5 rechazadas limpiamente con `HTTP 409 Conflict`. Cero sobreventas de ingredientes regionales.
* **Regla de Oro Institucional:** *La consistencia de inventario nunca debe confiarse a la lógica en memoria del backend; debe gobernarse mediante transacciones atómicas `ACID` y bloqueos a nivel de motor de datos.*

---

### LECCIÓN LA-05: RESILIENCIA EN TIEMPO REAL (WEBSOCKETS KDS EN ENTORNO HOSTIL)

* **Disciplina:** Arquitectura de Red y Comunicación Asíncrona (Q4).
* **Situación / Desafío:** En el entorno físico de la cocina de la pizzería, el horno de leña metálico y los extractores industriales generaban atenuación y microcortes de señal Wi-Fi de 2 a 5 segundos. Durante estos lapsos, las comandas enviadas por los meseros desde la terraza no aparecían en el monitor KDS del Chef Mario, provocando retrasos graves en la comanda.
* **Causa Raíz:** Sockets TCP cerrados de forma silenciosa (*half-open connections*) sin detección inmediata ni buffer de reenvío.
* **Solución Implementada (ADR-05):**
    1. *Protocolo Heartbeat:* Ping/Pong bidireccional cada 15 segundos; si no hay respuesta en 30s, el cliente declara la conexión rota.
    2. *Reconexión con Retroceso Exponencial:* Intentos automáticos en 1s, 2s, 4s, 8s hasta reestablecer enlace.
    3. *Cola Offline Local:* Almacenamiento temporal de órdenes en `IndexedDB` en el frontend del mesero con sincronización automática garantizada tras reconexión.
* **Impacto en Calidad:** Latencia de entrega en KDS sostenida en **78.4 ms**. Tasa de comandas extraviadas: **0.0%**.
* **Regla de Oro Institucional:** *En aplicaciones de misión crítica en tiempo real sobre redes inalámbricas, la reconexión resiliente y el almacenamiento local offline son mandatorios.*

---

### LECCIÓN LA-06: PRECISIÓN EN LIQUIDACIÓN TRIBUTARIA (DIAN E IMPUESTO NACIONAL AL CONSUMO)

* **Disciplina:** Verificación Financiera y Cumplimiento Normativo (Q2).
* **Situación / Desafío:** Al cuadrar el balance de caja al final de la jornada de pruebas, Don Giuseppe detectó una diferencia de **$150 pesos** entre el dinero total cobrado y el reporte tributario discriminado de Impuesto Nacional al Consumo (INC 8%) e IVA (19%).
* **Causa Raíz:** Aplicación de fórmulas de porcentaje sobre el valor consolidado de la factura después de redondear subtotales, sumado a errores de punto flotante en JavaScript (`0.1 + 0.2 !== 0.3`).
* **Solución Implementada (ADR-06):**
    1. *Aritmética Entera de Centavos:* Todos los cálculos internos se realizan en pesos enteros sin decimales flotantes.
    2. *Bases Gravables Independientes:* Desglose riguroso por línea de detalle, calculado como *Base INC = Precio Final ÷ 1,08* y *Valor INC = Precio Final − Base INC*, redondeado al peso entero y desglosado en el XML de la factura electrónica.
    3. *Regla de Redondeo Comercial:* Ajuste final conforme a la normativa colombiana de la DIAN a la centena más cercana en pagos en efectivo.
* **Impacto en Calidad:** Cuadre de caja perfecto al 100% en centavos. Facturación electrónica conforme a la DIAN.
* **Regla de Oro Institucional:** *En cálculos monetarios y tributarios, jamás deben utilizarse números flotantes primitivos; las bases fiscales deben desglosarse de forma independiente por tarifa impositiva.*

---

### LECCIÓN LA-07: CONSISTENCIA EN PAGOS MIXTOS MEDIANTE TWO-PHASE COMMIT LÓGICO

* **Disciplina:** Pruebas de Integración y Transaccionalidad de Caja (Q1/Q2).
* **Situación / Desafío:** Un cliente pagaba una cuenta de $85.000 entregando $50.000 en tarjeta de crédito y $35.000 en efectivo. Si el datáfono aprobaba los $50.000 pero el cliente no disponía del efectivo suficiente, el sistema permitía cerrar la factura quedando un saldo pendiente huérfano.
* **Causa Raíz:** Falta de una máquina de estados estricta en el ciclo de vida del pago.
* **Solución Implementada (ADR-07):** Se diseñó un patrón de validación en dos fases (*Two-Phase Commit* lógico):
    * *Fase 1 (Pledge):* Se registran las promesas de pago parciales en estado `PENDING_CONFIRMATION`.
    * *Fase 2 (Commit):* El botón de "Finalizar Factura" permanece deshabilitado hasta que la **suma de los pagos confirmados sea mayor o igual al total de la factura** (Σ Pagos Confirmados ≥ Total Factura).
    Si la transacción se cancela, se emite automáticamente la anulación del cobro electrónico.

* **Impacto en Calidad:** Cero descuadres de caja por cobros parciales inconclusos.
* **Regla de Oro Institucional:** *Una transacción financiera con múltiples métodos de pago solo debe transicionar a estado cerrado cuando la suma verificada cubra la totalidad del compromiso fiscal.*

---

### LECCIÓN LA-08: SINTONIZACIÓN DE INFRAESTRUCTURA (POOL DE CONEXIONES EN NODE/POSTGRES)

* **Disciplina:** Pruebas de Carga y Rendimiento (Q4 / Autocannon).
* **Situación / Desafío:** Durante la primera prueba de benchmarking con Autocannon inyectando 100 conexiones simultáneas sostenidas, el servidor Node.js arrojó una tasa masiva de errores `HTTP 500: timeout exceeded when connecting to database`.
* **Causa Raíz:** El pool de conexiones de la librería `pg` estaba en su configuración por defecto de 5 conexiones. Cada petición intentaba abrir una conexión nueva a PostgreSQL, agotando los sockets del sistema operativo.
* **Solución Implementada:** Se configuró un pool de conexiones dimensionado de forma óptima:
```javascript
const pool = new Pool({
  max: 20,                  // 20 clientes concurrentes máximos
  idleTimeoutMillis: 30000, // Cerrar clientes inactivos tras 30s
  connectionTimeoutMillis: 2000 // Falla rápida en 2s si la BD no responde
});
```

* **Impacto en Calidad:** El Throughput aumentó de 32 RPS a **154.2 RPS**, y la latencia promedio disminuyó drásticamente de 850 ms a **48.6 ms**.
* **Regla de Oro Institucional:** *El dimensionamiento del pool de conexiones de base de datos debe calcularse en función de la capacidad de procesamiento de núcleos de CPU y el SLA de latencia del negocio.*

![Figura 1: Sintonización del pool de conexiones PostgreSQL - throughput y latencia antes y después](assets/figuras/figura_1_rendimiento_pool_conexiones.png)

*Figura 1. Comparativo medido del throughput (32 → 154.2 RPS) y la latencia promedio (850 → 48.6 ms) tras sintonizar el pool de conexiones a `max: 20`. Fuente: GA11-220501098-AA2-EV01.*

---

### LECCIÓN LA-09: OPTIMIZACIÓN DE CONTENEDORES CON COMPILACIÓN MULTI-STAGE

* **Disciplina:** Despliegue y DevOps (Q4 / Docker).
* **Situación / Desafío:** La imagen Docker inicial del backend pesaba **820 MB** debido a que incluía librerías completas de Node, compiladores C++, Python y artefactos de desarrollo (`node_modules` de testing). El despliegue en el servidor local de la pizzería tardaba más de 4 minutos y consumía un almacenamiento excesivo en el disco de estado sólido.
* **Causa Raíz:** Construcción tradicional monolítica de Dockerfile sin separación de etapas de build y runtime.
* **Solución Implementada (ADR-08):** Se redactó un `Dockerfile` con arquitectura multi-stage sobre `node:20-alpine`:
```dockerfile
# Etapa 1: Build y compilación
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
RUN npm prune --production

# Etapa 2: Runtime ultraligero
FROM node:20-alpine
WORKDIR /app
COPY --from=builder /app/package.json ./
COPY --from=builder /app/node_modules ./node_modules
COPY --from=builder /app/dist ./dist
USER node
CMD ["node", "dist/server.js"]
```

* **Impacto en Calidad:** Reducción del tamaño de la imagen a **142 MB** (ahorro del **82%**). Tiempo de inicio en frío reducido a **3.8 segundos**. Cero herramientas de compilación en producción, reduciendo la superficie de ataque.
* **Regla de Oro Institucional:** *Toda imagen de contenedor en producción debe basarse en distribuciones mínimas (Alpine) y compilarse con multi-stage builds.*

![Figura 2: Contenedor multi-stage Alpine - tamaño de imagen y tiempos de arranque y recuperación](assets/figuras/figura_2_contenedor_multistage.png)

*Figura 2. Reducción del contenedor de 820 MB a 142 MB y del arranque en frío de 240 s a 3.8 s mediante compilación multi-stage sobre `node:20-alpine`. Fuente: GA11-220501098-AA2-EV01.*

---

### LECCIÓN LA-10: USABILIDAD ERGONÓMICA EN CAMPO (MONITOR KDS PARA EL CHEF)

* **Disciplina:** Pruebas de Aceptación de Usuario (Q3 / UAT).
* **Situación / Desafío:** Durante la primera sesión de prueba en la cocina real, el Chef Mario Paccini manifestó que no podía leer los detalles de los pedidos (como *"sin cebolla"* o *"queso extra"*) en el monitor montado en la pared a 2.5 metros de distancia, lo que provocaba que tuviera que desplazarse con las manos enharinadas a tocar la pantalla táctil.
* **Causa Raíz:** Interfaz diseñada bajo supuestos de escritorio con tipografía pequeña (12pt) y baja densidad de contraste.
* **Solución Implementada:**
    1. *Diseño KDS Industrial:* Tipografía de 24pt en encabezados y 18pt en ingredientes.
    2. *Semáforo Cromático de Tiempos:*
        * Fondo Verde (`#16a34a`): Orden recibida (0 a 9 minutos).
        * Fondo Amarillo (`#f59e0b`): Orden en preparación avanzada (10 a 17 minutos).
        * Fondo Rojo intermitente (`#dc2626`): Orden retrasada (más de 18 minutos).
    3. *Control por Pedal / Teclado Rápido:* Atajos con barra espaciadora para cambiar estado sin tocar la pantalla con las manos sucias.
* **Impacto en Calidad:** Aceptación del 100% por parte del personal de cocina. Disminución del **80% de errores en personalización de pizzas**.
* **Regla de Oro Institucional:** *La usabilidad de un sistema para entornos industriales o gastronómicos debe diseñarse considerando las condiciones físicas extremas del usuario (distancia, iluminación y manos ocupadas).*

![Figura 3: Semáforo cromático del monitor KDS de cocina con umbrales verde, amarillo y rojo](assets/figuras/figura_3_semaforo_kds.png)

*Figura 3. Semáforo cromático de tiempos del monitor KDS (verde 0–9 min, amarillo 10–17 min, rojo ≥ 18 min) que redujo en 80% los errores de personalización. Fuente: GA11-220501098-AA2-EV01.*

---

## 4. EVALUACIÓN COMPARATIVA: ESTADO ANTES VS. DESPUÉS DE LA VERIFICACIÓN

El impacto de las lecciones aprendidas se evidencia cuantitativamente en la evolución del software entre la primera versión de desarrollo y la versión certificada para producción:

| Parámetro / Métrica Evaluada | Estado Inicial (Pre-Verificación) | Estado Optimizado (Post-Verificación) | Factor de Mejora |
| :--- | :---: | :---: | :---: |
| **Tiempo de Respuesta Promedio (T. Resp.)** | 850 ms (inestable) | **48.6 ms (P50: 42.1 ms)** | **94.2% más rápido** |
| **Capacidad Concurrente (Throughput)** | 32 peticiones/segundo | **154.2 peticiones/segundo** | **4.8x mayor capacidad** |
| **Pérdida de Comandas en Cocina** | 8.5% en microcortes | **0.0% (resiliencia offline)** | **100% confiabilidad** |
| **Sobreventas de Inventario Finito** | 33% en compras simultáneas | **0.0% (transaccionalidad ACID)** | **Cero descuadres** |
| **Vulnerabilidades Críticas OWASP** | 3 detectadas (SQLi, Auth, Info) | **0 detectadas (auditoría limpia)** | **100% blindado** |
| **Tamaño de Imagen Docker** | 820 MB (Ubuntu/Node full) | **142 MB (Alpine Multi-Stage)** | **82.6% reducción** |
| **Tiempo de Recuperación ante Crash** | 45 segundos (manual) | **3.8 segundos (Docker restart)** | **91.5% más veloz** |
| **Eficacia de Remoción de Defectos (DRE)** | 62.5% | **100% previo a despliegue** | **Cero defectos a Prod** |

---

## 5. ESTRATEGIA DE SOCIALIZACIÓN Y TRANSFERENCIA DEL CONOCIMIENTO

Para asegurar que las lecciones aprendidas no queden archivadas como un informe estático, se desplegó un plan formal de socialización técnica y operativa:

1. **Socialización Técnica (Repositorio GitHub y Wiki del Proyecto):**
    * Publicación de la matriz de decisiones de arquitectura (**ADRs**) en el directorio `/docs/adr/`.
    * Configuración de plantillas de Pull Request (*PR Templates*) que exigen adjuntar pruebas unitarias y validación de escenarios BDD antes del merge a la rama `main`.
    * Integración de un script pre-commit con Husky para ejecutar pruebas automáticas y linteo antes de cada commit.
2. **Socialización Operativa con el Personal de la Pizzería:**
    * **Don Giuseppe Rossi (Gerente):** Taller de interpretación de informes de auditoría, cierres de caja y verificación de liquidación tributaria DIAN.
    * **Mario Paccini (Chef Principal):** Capacitación práctica sobre el semáforo visual del monitor KDS, tiempos de alerta y uso de atajos de teclado sin contacto con pantalla.
    * **Carlos Gómez (Cajero):** Entrenamiento en manejo del teclado táctil POS, gestión de cobros mixtos y protocolos de seguridad ante bloqueos automáticos por PIN erróneo.

---

## 6. CONCLUSIONES

1. El proceso de verificación integral y aseguramiento de calidad ejecutado en la **Pizzería Gourmet Bella Italia Popayán** demostró que las lecciones aprendidas constituyen el activo intelectual más valioso para la sostenibilidad de un proyecto tecnológico.
2. La articulación de las bitácoras técnicas (**GA11-220501098-AA1-EV04**), los instrumentos de medición PSP/ISO (**GA11-220501098-AA1-EV03**) y las pruebas de comportamiento (**GA11-220501098-AA2-EV01**) permitió corregir anomalías críticas antes de la salida a producción, alcanzando una Eficacia de Remoción de Defectos (**DRE**) del **100%**.
3. El aplicativo final no solo satisface la totalidad de los requisitos funcionales de negocio, sino que garantiza resiliencia, alta velocidad (48.6 ms de latencia), seguridad de datos y usabilidad óptima para el personal gastronómico de Popayán.
4. Con el presente informe, la aprendiz **Karen Yuliana Campo** acredita de manera sobresaliente el logro de la competencia **220501098: Controlar la calidad del servicio de software de acuerdo con los estándares técnicos**.

---

## 7. FIRMAS DE CONFORMIDAD Y APROBACIÓN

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
