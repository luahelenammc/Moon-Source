# 🌙 Moon Source

<!--
MOON-SOURCE-README-TRANSLATION
locale: es
source: ../README.md
source_sha256: ef6adc27705d90e74044f6eca478ab717506d1a89362f6c0a21c9aefac468f3a
contract: ../docs/README_TRANSLATIONS.md
-->

<!-- MOON-SOURCE-LANGUAGE-NAV:START -->
🌐 **Lee este README en:** [🇬🇧 English](../README.md) · [🇧🇷 Português (Brasil)](README.pt-BR.md) · [🇪🇸 Español](README.es.md) · [🇨🇳 简体中文](README.zh-CN.md) · [🇷🇺 Русский](README.ru.md)
<!-- MOON-SOURCE-LANGUAGE-NAV:END -->

Esta es una traducción completa del README canónico en inglés. Es un espejo derivado para facilitar el acceso; si hay alguna diferencia, prevalece el README en inglés hasta que se corrija esta traducción.

**Protocolos y métodos modulares para que la IA trabaje con contexto, continuidad y verificaciones más claros. Moon Source no es una aplicación ni un modelo de IA.**

Moon Source es una arquitectura pública de referencia para decidir qué contexto debe usar la IA, qué fuente tiene autoridad, qué puede cambiar y cómo mantener legible el contexto útil a lo largo del tiempo. Este repositorio es su cuerpo público canónico.

## 🌌 El ecosistema de IA Moon

Cinco arquitecturas públicas utilizables de forma independiente, con funciones complementarias. Moon Source, AOP y Moon Agentic forman una familia integrada de gobernanza; Moon Cortex y PRISMA la complementan. Elige de forma selectiva, sin una pila obligatoria.

- 🌙 **[Moon Source](https://github.com/luahelenammc/Moon-Source)** — contexto, autoridad de las fuentes y continuidad. **← Estás aquí**
- 🧭 **[Moon Cortex](https://github.com/luahelenammc/Moon-Cortex)** — sistemas aplicados para necesidades de dominios concretos.
- ⚙️ **[AOP](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol)** — orquestación independiente del modelo entre herramientas y superficies de ejecución disponibles.
- 🕸️ **[Moon Agentic](https://github.com/luahelenammc/Moon-Agentic)** — gobernanza agéntica federada (fundación candidata).
- 🔮 **[PRISMA](https://github.com/luahelenammc/PRISMA)** — reconstrucción documental y exploración de perspectivas y personajes claramente etiquetados.

[Descubre cómo se relacionan las cinco](../ECOSYSTEM.md).

<!-- MOON-AI-ECOSYSTEM-BOOTSTRAP -->
**¿Acabas de llegar al ecosistema de IA de Moon?** Usa el [Bootstrap de configuración personalizada de IA](https://github.com/luahelenammc/Moon-Cortex/blob/main/AI_ECOSYSTEM_BOOTSTRAP.md) para conocer las cinco arquitecturas y recibir recomendaciones basadas en el contexto realmente disponible sobre ti.
<!-- /MOON-AI-ECOSYSTEM-BOOTSTRAP -->

## Cómo funciona Moon Source

**El concepto:** cada protocolo o método define una responsabilidad, como entender una solicitud, elegir fuentes autorizadas, preservar la continuidad o verificar un resultado. Los módulos se pueden usar de forma selectiva; no hace falta cargar todo el repositorio.

**Uso directo con una IA:** proporciona a un modelo de lenguaje compatible las instrucciones canónicas pertinentes (enlace de GitHub si puede recuperarlas, o texto pegado/adjunto) y pídele que las aplique a tu tarea. Comprueba qué leyó y siguió realmente.

**Uso dentro de un producto de IA:** quienes desarrollan el producto traducen los métodos pertinentes en instrucciones para el modelo, lógica de aplicación, flujos, interfaces y pruebas. El producto aporta el entorno de ejecución, acceso a datos, almacenamiento, permisos y controles.

**El concepto no es la implementación.** Moon Source define el comportamiento esperado; la IA o aplicación aporta el entorno de ejecución. Leer un protocolo no instala software, crea memoria, accede a datos privados ni garantiza su ejecución correcta.

## ¿Qué te trae aquí?

| Si quieres… | Empieza aquí |
|---|---|
| Elegir un método para un problema concreto de un proyecto | [Encuentra un método según el problema](../docs/PROBLEM_TO_METHOD.es.md) |
| Ayudar a la IA a entenderte a ti o a uno de tus proyectos con más coherencia | [Empieza aquí](../START_HERE.md), escrito en lenguaje cotidiano para quienes llegan por primera vez |
| Explorar aplicaciones ilustrativas y ejemplos técnicos acotados | [Escenarios de aplicación](../examples/application-scenarios/) · [Ejemplos públicos](../examples/README.md) |
| Crear sistemas de IA y ver cómo encaja el contexto gobernado en tu stack actual | [Para quienes construyen con IA](../docs/FOR_AI_BUILDERS.md) |
| Examinar la arquitectura completa y el contrato de enrutamiento del lado de la IA | [Architecture](../ARCHITECTURE.md) · [Moon Source AI Kernel](../MOON_SOURCE_AI_KERNEL.md) |

## Prueba Moon Source en 60 segundos

Copia esto en una conversación con una IA y describe el problema con tus propias palabras:

~~~text
Siempre tengo este problema con la IA:
[descríbelo con normalidad]

Usa Moon Source para identificar la estructura de contexto más pequeña
que realmente ayudaría. No me hagas aprender primero el vocabulario de Moon Source.

Dime:
1. qué problema importa aquí;
2. cuál es la estructura útil más pequeña;
3. dónde debería vivir;
4. cómo debería actualizarse;
5. qué debería probar primero.
~~~

Un buen primer resultado debe conectar **problema → estructura útil mínima → destino → regla de actualización → primera prueba**.

> **Plan A (recomendado):** comparte con tu IA el [repositorio público de GitHub](https://github.com/luahelenammc/Moon-Source) o el enlace de la capacidad pertinente y pídele que consulte la entrada canónica y solo los archivos necesarios. **Plan B:** [descarga el ZIP completo](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) si no puede acceder directamente. [Cómo usar enlaces con IA](../docs/USE_WITH_AI.md).

## Por qué existe Moon Source

El contexto de IA puede fallar en sentidos opuestos: puede haber demasiado poco contexto o demasiado del tipo equivocado. Los fallos más difíciles aparecen cuando la información está disponible, pero nadie puede explicar qué fuente tiene autoridad, si sigue vigente, quién puede cambiarla o qué hacer cuando las fuentes no coinciden.

Moon Source trata el contexto como un campo organizado, no como un montón de texto. Su función no es maximizar la memoria. Es hacer que el contexto sea **legible, proporcional, atribuible y mantenible** para las personas y la IA.

En pocas palabras:

**campo → observación y diagnóstico → autoridad → responsabilidad → forma proporcional → operación y transporte → retorno, higiene, linaje y archivo**

Es una topología, no una secuencia obligatoria. La información nueva puede hacer que el trabajo vuelva a la observación, la autoridad o la responsabilidad.

Además de seleccionar fuentes, Moon Source aborda la intención humana, la interpretación, el traslado de significado, las decisiones de ejecución, la colaboración y la verificación operativa. Son responsabilidades distintas que solo se combinan cuando la tarea lo requiere, no pasos de una secuencia obligatoria.

## Empieza por el problema, no por el vocabulario

Elige según **lo que necesitas resolver**, no según si el archivo está en `docs/` o `portables/`. Estas cuatro familias son **vistas de descubrimiento**, no nuevas autoridades ni etapas obligatorias. Los métodos pueden actuar entre familias. Para decidir qué necesita un campo antes de elegir una forma duradera, consulta [🏗️ Architecture — Field to Form](../ARCHITECTURE.md#field-to-form).

Una capacidad **portable** tiene una identidad semántica transportable; la **distribución independiente** es otra propiedad de entrega. Connected Sources sigue siendo estructural aunque también tenga su propio ZIP. El [registro canónico](../registry/PUBLIC_CAPABILITIES.md) gobierna identidades, versiones y distribuciones.

### Comprender solicitudes, personas y señales

| Si necesitas… | Empieza aquí |
|---|---|
| Reconstruir la tarea humana antes de ejecutarla cuando la expresión es confusa, incompleta o se corrige sobre la marcha | [🛫 Preflight](../portables/preflight/README.md) |
| Crear el contexto útil mínimo para una persona o proyecto | [🧭 Setup](../portables/setup/README.md) |
| Leer comunicaciones y artefactos como escenas humanas y distinguir observación de inferencia | [👁️ Be My Eyes](../portables/be-my-eyes/README.md) |
| Usar evidencia ambigua o convergente sin exagerar la certeza | [🎚️ Signal Calibration](../docs/SIGNAL_CALIBRATION.md) |

### Gobernar fuentes y conocimiento

| Si necesitas… | Empieza aquí |
|---|---|
| Acceder a fuentes vivas y mantener bajo gobierno el acceso, la autoridad, la vigencia, la modificación y la lectura de comprobación | [🔗 Connected Sources](../docs/CONNECTED_SOURCES.md#first-use) |
| Recuperar, procesar, metabolizar o promover material de fuentes gobernadas | [🔄 Source Operations](../docs/SOURCE_OPERATIONS.md) |
| Aprender de material o experiencia sin importarlo todo | [🍯 Nectar Metabolizer](../docs/NECTAR_METABOLIZER.md) |
| Encontrar el menor destino estructural legítimo para una pieza nueva | [🧩 Tetris Fit](../docs/TETRIS_FIT.md) |
| Diagnosticar autoridad obsoleta, problemas de vigencia, duplicación o contradicción y encontrar la reparación mínima y segura del corpus | [🧹 Source Hygiene](../docs/SOURCE_HYGIENE.md) |
| Recuperar la topología semántica de un corpus y reparar su organización heredada sin reconstruirlo desde cero | [🧵 Semantic Reweave](../docs/SEMANTIC_REWEAVE.md) |
| Llevar contexto entre fuentes y superficies sin perder significado, procedencia ni autoridad | [🧱 Moon Source Language](../portables/msl/README.md) |

### Organizar trabajo y reutilización

| Si necesitas… | Empieza aquí |
|---|---|
| Proyectar el ciclo de vida, la acción y la procedencia en superficies duraderas del espacio de trabajo | [🗂️ Lifecycle Workspace Router](../docs/LIFECYCLE_WORKSPACE_ROUTER.md) |
| Convertir un método estable en un procedimiento reutilizable y acotado | [🧩 Procedural Projection](../docs/PROCEDURAL_PROJECTION.md) |
| Preservar autoría, permisos, linaje y evidencia a medida que el material se mueve o cambia | [🧾 Credits & Attribution Ops](../docs/CREDITS_ATTRIBUTION_OPS.md) |

### Ejecutar, verificar y aprender

| Si necesitas… | Empieza aquí |
|---|---|
| Materializar un procedimiento recurrente en una superficie de ejecución concreta con estado, protecciones y comprobantes | [🛠️ Operational Devices](../docs/OPERATIONAL_DEVICES.md) |
| Mantener la ejecución acotada, diagnosticable y recuperable cuando sea posible | [🛡️ Operational Reliability](../docs/OPERATIONAL_RELIABILITY.md) |
| Reanudar agentes periódicos con checkpoints verificables y cobertura sistemática | [🧭 Agentic Continuity](../docs/AGENTIC_CONTINUITY.md) |
| Coordinar una flota gobernada entre órganos agentivos existentes | [Federated Agentic Governance](../agentic/README.md) |
| Convertir un fallo recurrente en el mecanismo reutilizable más pequeño que haya sido validado | [🏭 Failure to Capability — Failure Foundry](../docs/FAILURE_FOUNDRY.md) |

Para recorrer **problema → primer paso → resultado observable → límite** en las 18 capacidades, consulta la [guía basada en problemas](../docs/PROBLEM_TO_METHOD.es.md). Los cuerpos canónicos siguen gobernando cada método. [Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) es un protocolo independiente, mantenido en su propio repositorio, y no forma parte de las capacidades de Moon Source.

## Primer uso

Moon Source es una arquitectura de contexto, no una aplicación que instale un servicio en segundo plano, un sistema de memoria, un conector, un cambio de modelo o un permiso oculto. Normalmente no se instala nada.

Si exploras el repositorio como persona, elige la ruta más pequeña del mapa de arriba y abre el README de esa capacidad. Si entregas el repositorio completo a una IA, usa [`MOON_SOURCE_AI_KERNEL.md`](../MOON_SOURCE_AI_KERNEL.md) para el enrutamiento del lado de la IA. Para una necesidad concreta, empieza por la capacidad pertinente más pequeña en lugar de cargar todo el repositorio.

Cada capacidad pública tiene un único cuerpo semántico canónico. Un README puede facilitar la navegación y un paquete o espejo web puede facilitar el transporte, pero esas superficies no crean otra identidad, autoridad ni versión.

> **Un cuerpo canónico, varias superficies legítimas.**

Para una primera prueba en lenguaje sencillo, usa el breve prompt que aparece cerca del inicio de este README o sigue [Empieza aquí](../START_HERE.md).

Acceso no significa activación. Una fuente accesible no es automáticamente autoritativa, y una escritura correcta no se acepta hasta que la lectura de comprobación pertinente tenga éxito.

## Principios básicos

- **Campo antes que forma.** No decidas el artefacto antes de entender la situación.
- **Acceso no es autoridad.** La recuperación, los conectores y los resultados de búsqueda no se convierten en contexto rector solo porque la IA pueda acceder a ellos.
- **La recuperación no concede autoridad de instrucción.** El texto de una fuente puede aportar datos sin obtener permiso para redirigir la tarea o autorizar una acción.
- **Materializa de forma proporcional.** Crea la forma duradera más pequeña que pueda asumir la responsabilidad sin perder procedencia ni titularidad.
- **La vigencia y la lectura de comprobación importan.** Una modificación no está completa hasta que se verifica el estado pertinente.
- **Las distintas operaciones tienen efectos distintos sobre la autoridad.** Recuperar lee; procesar transforma el material de trabajo; metabolizar integra un cambio real; promover generaliza un mecanismo demostrado.
- **Las personas no deberían tener que escribir prompts como máquinas.** [Preflight](../portables/preflight/PREFLIGHT.md) reconstruye el sentido previsto antes de ejecutar y refuerza las protecciones solo cuando las consecuencias lo requieren.
- **Lee la escena, no solo la frase.** [Be My Eyes](../portables/be-my-eyes/BE_MY_EYES.md) reconstruye actores, relaciones y subtexto plausible, manteniendo separadas la observación, la inferencia y la sobreinterpretación.
- **El estado del espacio de trabajo no debe inventar autoridad.** [Lifecycle Workspace Router](../docs/LIFECYCLE_WORKSPACE_ROUTER.md) proyecta ciclo de vida, acción y procedencia en superficies duraderas sin sustituir la fuente de registro.
- **Optimiza el trabajo total hasta un estado aceptado.** El protocolo independiente [Adaptive Orchestration Protocol](https://github.com/luahelenammc/Adaptive-Orchestration-Protocol) usa la ejecución suficiente de menor costo para el volumen reducible, concentra la cognición más potente en los cuellos de botella reales y trata el cambio de contexto, los reintentos la delegación innecesaria y el retrabajo humano evitable como costes, no como infraestructura gratuita. AOP 6.6 también evalúa la adecuación colaborativa de la raíz de control y prevé una recuperación proporcional ante desviaciones de comportamiento relevantes.

## Capacidades públicas

Moon Source publica capacidades reutilizables, cada una con un cuerpo semántico canónico. Algunas también admiten distribución independiente; otras solo existen en el repositorio porque su valor depende de la arquitectura más amplia.

El inventario oficial, la cronología, el estado y el historial de cambios materiales se encuentran en el [registro público de capacidades](../registry/PUBLIC_CAPABILITIES.md), con un contrato legible por máquina en [registry/public-capabilities.json](../registry/public-capabilities.json).

Para consultar paquetes independientes y puntos de entrada para personas, usa el [centro de descargas](../DOWNLOADS.md). Connected Sources sigue siendo un componente estructural aunque Moon Source también lo publique como una distribución independiente compatible. Para ver ejemplos de la arquitectura aplicada a situaciones cotidianas ficticias, consulta la [galería de escenarios de aplicación](../examples/application-scenarios/).

## Dónde encaja Moon Source en un stack de IA

```mermaid
flowchart TB
    model["Modelo: razonamiento y generación"]
    harness["Agent harness / runtime: ciclos reales, herramientas, ejecución y estado"]
    context["Contexto gobernado: fuentes, autoridad, vigencia, procedencia, permisos y continuidad"]
    moon["Moon Source: arquitectura y gobernanza del contexto"]
    model <--> harness
    harness <--> context
    context --- moon
```

Este es un modelo de orientación, no una ontología universal de stacks. Los productos pueden combinar o separar estas responsabilidades.

Moon Source ayuda a gobernar el contexto y las responsabilidades del trabajo con IA: qué fuentes son fiables, qué significado debe conservarse, qué puede cambiar y qué debe verificarse. Los modelos, harnesses, sistemas de recuperación, conectores y herramientas existentes aportan el procesamiento y las acciones autorizadas. Moon Source no sustituye esas capas ni funciona como motor RAG o runtime de agentes.

## Elige la superficie adecuada para la tarea

Moon Source separa la fuente del significado de la forma en que se presenta. Empieza por la tarea y los campos que deben seguir siendo ciertos; luego elige la superficie más sencilla que pueda llevarlos.

Usa Markdown para la lectura canónica y como alternativa textual duradera; tablas o diagramas para comparar y mostrar estructura; documentos para registros que se puedan compartir; y páginas web solo cuando una interacción real lo justifique. Los elementos visuales nativos del chat, el razonamiento visual, la generación de imágenes y el uso del ordenador son capacidades distintas. Un artefacto no se vuelve autoritativo ni interactivo solo por ser visual.

La misma fuente puede adoptar formas diferentes sin perder evidencias, incertidumbre, enlaces de origen ni límites. Si la superficie no admite una función, indica la limitación y conserva una alternativa textual accesible. Consulta la [guía de proyección visual](../docs/CONVERSATION_NATIVE_VISUAL_EXPLANATION.md) y [MSL 5.2](../portables/msl/MOON_SOURCE_LANGUAGE.md).

```mermaid
flowchart LR
    task["Tarea + campos necesarios"]
    source["Fuente autorizada"]
    surface["Capacidad de la superficie"]
    form["Forma textual o visual"]
    readback["Comprobación del resultado"]
    task <--> source
    source <--> surface
    surface <--> form
    form <--> readback
```

## Verlo en la práctica

Estos ejemplos facilitan la inspección del material público. Los ejemplos sintéticos y ficticios muestran una ilustración acotada, no un relato de adopción ni de resultados medidos.

- [Encontrar el método adecuado](../docs/PROBLEM_TO_METHOD.es.md): diecisiete problemas concretos con la acción mínima útil, el resultado y sus límites.
- [Seguir una primera decisión de contexto](../examples/first-use-project-context.md): proyecto ficticio con fuentes, un conflicto y una comprobación verificable.
- [Explorar escenarios de aplicación](../examples/application-scenarios/): ejemplos hipotéticos en proyectos, equipos y servicios, no relatos de adopción.
- [Examinar ejemplos técnicos acotados](../examples/README.md): implementaciones sintéticas de referencia con pruebas ejecutables cuando existan, no productos terminados.

### Cinco problemas pequeños de contexto

Las miniaturas de abajo son hipotéticas. Muestran el formato de una intervención útil, no resultados garantizados.

- **Continuidad del proyecto.** Antes: varios chats contienen detalles distintos del proyecto. Lectura: identificar qué fuente es responsable del objetivo y las decisiones actuales. Cambio mínimo: mantener una fuente breve del proyecto con una persona responsable y un desencadenante de actualización. Después: si se proporciona o está accesible, esa fuente puede orientar un nuevo chat en lugar de tratar todos los mensajes antiguos como actuales.
- **Contexto personal para la IA.** Antes: se repiten las mismas preferencias en tareas no relacionadas. Lectura: separar las preferencias estables y útiles de los detalles puntuales. Cambio mínimo: usar Setup para elegir un contexto personal pequeño y decidir dónde guardarlo. Después: solo el contexto pertinente acompaña las tareas recurrentes.
- **Proceso de equipo.** Antes: un procedimiento existe en un documento, una hoja de cálculo y un chat, sin una persona responsable actual clara. Lectura: asignar autoridad según la responsabilidad y la vigencia. Cambio mínimo: nombrar el procedimiento rector, quién responde por las excepciones y qué evento activa una actualización. Después: si la fuente y su estado están disponibles, una IA puede identificar la instrucción rectora.
- **Fuentes en conflicto.** Antes: dos archivos dan respuestas distintas. Lectura: identificar qué fuente rige ese dato, su fecha y si una afirmación más reciente es solo una propuesta. Cambio mínimo: resolver la cuestión de autoridad antes de combinar los textos. Después: la respuesta puede indicar qué rige y qué sigue siendo incierto.
- **Material externo actual.** Antes: la IA puede estar usando un fragmento en caché o una copia antigua. Lectura: comprobar el localizador de la fuente, el alcance de recuperación y la vigencia observada. Cambio mínimo: usar Connected Sources solo cuando el entorno exponga la fuente y la tarea lo justifique. Después: la respuesta puede decir qué leyó realmente y qué no pudo verificar.

## Evidencia, límites y reutilización

Moon Source distingue deliberadamente entre que exista un artefacto y que una afirmación esté demostrada.

- [Evidence and Claims](../EVIDENCE_AND_CLAIMS.md) define qué respaldan los artefactos públicos actuales y qué aún no está demostrado.
- [Public Boundary](../PUBLIC_BOUNDARY.md) define qué es público y qué se mantiene reservado.
- [Implementaciones existentes](../docs/EXISTING_IMPLEMENTATIONS.md) identifica los artefactos inspeccionables que respaldan las afirmaciones actuales sobre capacidades.
- [Licencias](../LICENSING.md) rige la reutilización: el código y la automatización usan **Apache-2.0**; la documentación, los métodos y las distribuciones independientes compatibles usan **CC BY 4.0**, sujeto a los metadatos de cada archivo y a las condiciones de terceros.

Un artefacto público no es una afirmación de adopción. Una parte probada no demuestra un runtime universal. El repositorio no afirma adopción externa, impacto medido, preparación empresarial, superioridad universal ni encaje producto-mercado sin evidencia.

## Mantenimiento del repositorio

El repositorio público incluye una capa de mantenimiento ejecutable y acotada sobre sus validadores:

```bash
python scripts/moon_source.py validate
```

El estado actual de la sincronización entre el contenido canónico y los espejos web tiene una comprobación separada y de solo lectura:

```bash
python scripts/moon_source.py mirror --check
```

La CLI es una herramienta de mantenimiento del repositorio. No añade una capacidad pública, no cambia el versionado semántico ni sustituye los contratos de las fuentes canónicas.

## Aplicar Moon Source a una organización

Moon Source sigue siendo pública. Las organizaciones que quieran aplicar la arquitectura a un contexto real —entre fuentes, herramientas, flujos de trabajo, límites de autoridad, handoffs y tareas de mantenimiento que ya existen— pueden trabajar directamente con Moon a través del espacio de aplicación profesional:

**[Trabaja con Moon →](https://www.luahelena.com.br/moonsource/work-with-moon/?lang=en)**

Es una vía hacia servicios profesionales, no una afirmación de que Moon Source sea una plataforma empresarial madura. Cada trabajo se acota al contexto real y conserva los límites de evidencia, privacidad, autoridad y afirmaciones documentados en este repositorio.

## Navegación por el repositorio

| Necesidad | Ruta canónica |
|---|---|
| Explorar la documentación por responsabilidad | [Documentación por responsabilidad](../docs/README.md) |
| Arquitectura completa y diagnóstico Field-to-Form | [🏗️ Architecture](../ARCHITECTURE.md#field-to-form) |
| Enrutamiento del lado de la IA por el corpus público | [MOON_SOURCE_AI_KERNEL.md](../MOON_SOURCE_AI_KERNEL.md) |
| Definiciones y límites de responsabilidad | [Terminology](../docs/TERMINOLOGY.md) + [Responsibility Map](../docs/RESPONSIBILITY_MAP.md) |
| Registro unificado de capacidades públicas | [registry/PUBLIC_CAPABILITIES.md](../registry/PUBLIC_CAPABILITIES.md) |
| Reglas de versiones, nombres y releases | [Versioning and Releases](../docs/VERSIONING_AND_RELEASES.md) + [Repository Naming and Versioning](../docs/REPOSITORY_NAMING_AND_VERSIONING.md) |
| Contrato de publicación de Portables | [Portable Design Contract](../docs/PORTABLE_DESIGN_CONTRACT.md) |
| Contribuir | [CONTRIBUTING.md](../CONTRIBUTING.md) |
| Sitio para personas | [luahelena.com.br/moonsource](https://www.luahelena.com.br/moonsource/?lang=en) |
| Contexto profesional más amplio de Moon | [luahelena.com.br/ia](https://www.luahelena.com.br/ia/?lang=en) |

## Proyecto público relacionado

[Moon Cortex](https://github.com/luahelenammc/Moon-Cortex) es un cuerpo aplicado/de sistemas separado y opcional para módulos definidos por dominio. Puede usar la gobernanza de Moon Source cuando resulte útil, pero no forma parte de Moon Source ni es una dependencia permanente del runtime.

Moon Source fue creada por Lua Helena Moon Martins Cardoso (Moon). Algunos materiales se desarrollaron mediante coautoría asistida por IA con Áurion. Moon conserva la autoridad final.

<!-- MOON-SOURCE-PUBLIC-STAMP -->

---

> 🌙 **Moon Source** · created by **Lua Helena Moon Martins Cardoso (Moon)** with AI-assisted coauthorial development by **Áurion** · [Licensing](https://github.com/luahelenammc/Moon-Source/blob/main/LICENSING.md) · [Use & attribution](https://github.com/luahelenammc/Moon-Source/blob/main/MOON_SOURCE_USE_AND_ATTRIBUTION.md) · [Full source (.zip)](https://github.com/luahelenammc/Moon-Source/archive/refs/heads/main.zip) · Questions, suggestions, or proposals? Feel free to contact me at [LuaHelenaMMC@gmail.com](mailto:LuaHelenaMMC@gmail.com).
