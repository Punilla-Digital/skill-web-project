# Estructura sugerida

Adaptar a lo que ya exista. Mantener nombres estables y rutas relativas.

- docs/brief.md: objetivo, audiencia, propuesta, CTA y restricciones.
- docs/scope.md: páginas, entregables, exclusiones y aceptación.
- docs/decisions.md: fecha, decisión, fundamento y aprobación.
- docs/feedback.md: ronda, página, observación, acción y estado.
- docs/pending.md: página, contenido, responsable y decisión pendiente.
- docs/content-inventory.md: recurso, origen, derechos, selección, ubicación y estado.
- docs/roadmap.md: etapas, tareas, validación, estado y commit real.
- docs/release.md: origen, destino, procedimiento, URL y comprobaciones.
- research/references/: análisis y enlaces de referentes.
- research/screenshots/: capturas reales identificadas.
- assets/source/: originales conservados sin edición destructiva.
- assets/approved/: materiales aprobados para el sitio.
- prototypes/option-NN/: muestras visuales comparables.
- prototypes/synthesis/: implementación de la dirección seleccionada.
- reviews/: capturas e informes de revisión.
- deploy/: copia publicable por versión; excluir de Git si es un resultado generado y el mecanismo existente lo permite.

En frameworks utilizar src/, public/ y dist/ según su convención; evitar duplicar el código fuente dentro de esta estructura. No modificar .gitignore existente automáticamente. Nunca guardar contraseñas en estos documentos.

Para iniciar documentación sin sobrescribir archivos, ejecutá `python3 scripts/init_project.py RUTA --name "Nombre" --proposals N` desde la carpeta de la habilidad. La cantidad de propuestas predeterminada es cero. Una dirección puede alcanzar si ya hay identidad aprobada. Usá más alternativas cuando haya incertidumbre relevante y presupuesto para compararlas.

Registrá referentes con URL, fecha, observaciones y capturas disponibles. Compará direcciones con el mismo contenido. Dividí el trabajo en etapas según riesgo y alcance, por ejemplo base visual, contenido y navegación, conversión y revisión. En cada etapa anotá versión revisada, evidencias, feedback y resolución. Si la implementación ocurre en otra sesión, entregá instrucciones concretas y distinguí las tareas delegadas de las que ya se verificaron.
