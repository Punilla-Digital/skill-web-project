# web-development 1.1.0

Habilidad de Punilla Digital para desarrollar landings y sitios institucionales con identidad propia. Conserva el método de relevamiento, investigación, propuestas, entregas por etapas, feedback y publicación autorizada de Web Project.

## Uso

Para instalar manualmente desde la raíz de este repositorio, exportá los archivos del tag local a la carpeta de habilidades. Usá una carpeta de destino nueva o vacía.

```bash
mkdir -p "$HOME/.agents/skills" && mkdir "$HOME/.agents/skills/web-development" &&
  git archive --format=tar v1.1.0 | tar -xf - -C "$HOME/.agents/skills/web-development"
```

Ejemplo de invocación:

> Usá $web-development para diseñar una landing gastronómica. Proponé la composición a partir del objetivo comercial, los medios aprobados y el presupuesto.

- [SKILL.md](SKILL.md) define el flujo de trabajo.
- [AGENTS.md](AGENTS.md) orienta el mantenimiento del repositorio.
- [Catálogo funcional](references/widgets.md) documenta los 18 widgets.
- [Composición e identidad](references/architecture.md), [integraciones](references/integrations.md), [estructura de proyecto](references/project-structure.md) y [calidad y publicación](references/quality.md) detallan el método.
- [Inicializador documental](scripts/init_project.py) conserva los archivos existentes y acepta `--proposals N` para crear carpetas de propuestas.
- [Simulación Astro](assets/astro-example/) implementa siete widgets con datos neutrales, una imagen de prueba y estilos locales.

## Validación local

Desde la raíz, ejecutá el validador de skill-creator con `python3 /ruta/a/skill-creator/scripts/quick_validate.py .`. Para el ejemplo, activá el Node de su `.nvmrc` con node-environment y ejecutá:

```bash
cd assets/astro-example
npm ci
npm test
npm run build
```

Las pruebas requieren Python 3, compilan variantes aisladas y comprueban el artefacto, incluidos los recursos y una ruta adicional de carta, mediante un servidor local de archivos. El build manual genera `assets/astro-example/dist/`. La simulación usa `noindex` y su CTA dirige a una sección local de horarios.

La validación de 1.0.0 cubre HTML generado, composición, cambio de identidad, reproducibilidad del build, anclas y servicio estático local. Quedan pendientes la revisión en un navegador real (apariencia responsive, interacción por teclado, contraste y rendimiento percibido) y la verificación en un hosting real. Los once widgets pendientes solo tienen contrato documentado. Consultá los [detalles técnicos de Astro y Sharp](assets/astro-example/README.md).

## Origen y licencia

- Habilidad de origen: `web-project`, derivada de la experiencia con PGB Flight.
- Repositorio de origen según el reflog de este clon: `https://github.com/Punilla-Digital/skill-web-project`.
- Commit de origen: `3b0b857acb788492ecabde46a56915cff8bf3a8c` (15 de octubre de 2026).
- Licencia: [LICENSE](LICENSE), conservada desde el commit de origen.

Consultá el [changelog](CHANGELOG.md) para el historial de versiones.

En entornos que impiden abrir sockets, ejecutá `npm test -- --files-only` para probar las rutas y recursos en el sistema de archivos. Registrá la verificación HTTP como pendiente.
