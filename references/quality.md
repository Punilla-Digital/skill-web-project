# Control de calidad, demos y publicación

- Revisá páginas completas en móvil y escritorio, reflujo, zoom, orden de lectura y navegación directa a cada ruta y ancla. Probá teclado, foco visible, contraste, nombres accesibles, semántica y preferencias de movimiento reducido.
- Verificá formatos, peso, dimensiones y carga de imágenes. Priorizá medios principales y postergá medios secundarios. Probá controles, subtítulos, poster y alternativa de videos. Registrá mediciones contra el presupuesto de rendimiento acordado.
- Revisá títulos y descripciones únicos, jerarquía de encabezados, idioma, texto alternativo, enlaces internos, canonical y sitemap de producción cuando correspondan. Confirmá los datos reales y permisos de textos, medios, marcas y reseñas.
- Probá enlaces, teléfonos, horarios, reservas, WhatsApp y formularios según su canal real. Acordá el backend o servicio externo si se requiere procesar datos. Para CV o consultas se puede usar un canal externo aprobado.
- Delegá el entorno a node-environment. Confirmá versiones y lockfile, compilá desde dependencias locales y revisá `dist/`. Para Astro usá salida estática sin adaptador de servidor. Enumerá rutas dinámicas con `getStaticPaths()`. Serví la salida con un servidor de archivos y verificá rutas directas y recursos desde la base prevista.
- Prepará una demo separada con `noindex`, enlaces bajo su subdirectorio y pendientes visibles. Para acceso restringido usá autenticación real. Prepará un informe breve con capturas reales, decisiones y enlace verificado cuando se solicite. Usá la skill PDF o QR correspondiente cuando esté disponible y el formato se requiera.
- Con el contenido aprobado y la publicación autorizada, verificá el directorio público en el alojamiento y subí el contenido de la salida estática. Para DonWeb, usá donweb-ftp-deploy si está disponible y validá el destino en el panel. Revisá la portada, rutas internas, recursos y CTA en la URL pública. Registrá destino, versión, resultado y mantenimiento.
[Guía oficial de despliegue de Astro](https://docs.astro.build/en/guides/deploy/)

## Paquete de producción

Para HTML, CSS y JavaScript sin compilador, reuní los archivos de ejecución en un directorio de entrega. Para Astro, copiá el contenido de la salida estática. Comprobá desde una copia separada que cada ruta arranca en un archivo servible, los enlaces relativos respetan la base de publicación y las páginas funcionan con un servidor de archivos sin Node. Excluí repositorio, dependencias de desarrollo, secretos, documentación de trabajo, prototipos, fuentes multimedia originales, mapas de código y archivos de configuración internos. Conservá solo HTML, recursos de ejecución y reglas de hosting revisadas.

Para analítica y publicidad, verificá eventos, consentimiento cuando corresponda y destinos de prueba antes del lanzamiento. Revisá enlaces y conversiones en modo de depuración, con los identificadores confirmados para el entorno.
