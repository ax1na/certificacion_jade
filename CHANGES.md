Cambios de estilo - texto más oscuro

- Fecha: 21 de octubre de 2025
- Archivo modificado: base/templates/base.html
- Qué se cambió:
  - Variables CSS `--text-dark` y `--text-light` ajustadas a tonos más oscuros (`#222222` y `#555555`) para mejorar la legibilidad.
  - Se reemplazaron usos directos de `color: #fff` en la barra de navegación y en los encabezados de tabla (`thead th`) por la variable `--text-dark`.
- Motivo: mejorar contraste y accesibilidad en el contenido de texto.

Notas:
- Los iconos que aparecen sobre fondos de color (clases `bg-*`) se mantienen en `text-white` para preservar contraste contra el fondo de color.
- Si desea que esos iconos también sean más oscuros, indíquelo y los cambiaré a `var(--text-dark)` o a un color específico.

Cambios adicionales:
- Se aplicó la clase `title-dark` en `auth.html` para los encabezados del login/registro ("Bienvenid@s", "Registrarse", "Iniciar Sesión").
- Otras plantillas todavía contienen la clase `text-gradient` (por ejemplo `dashboard.html`, `peliculas/detalle.html`, `peliculas/form.html`). Si quieres que esos títulos también sean oscuros, puedo reemplazarlos de la misma forma.

Actualización adicional:
- Se cambiaron los encabezados en `dashboard.html` (h1 bienvenida y h2 "Mi lista de películas") para usar `title-dark` y mostrar texto más oscuro.

Oscurecimiento global:
- Se actualizó la paleta global en `base/templates/base.html` (variables CSS) para tonos más oscuros.
- Se reemplazaron fondos blancos de tarjetas, tablas y list-group por `--surface` y se ajustaron colores de alertas, botones e info para mayor contraste.

Archivos modificados:
- `base/templates/base.html` (paleta y estilos globales)
- `base/templates/auth.html` (encabezados login/registro)
- `base/templates/dashboard.html` (encabezados)

Prueba rápida:
- Levanta la app y revisa las páginas: la paleta general será más oscura y los textos más legibles. Si algún elemento te parece demasiado oscuro o quieres un tema completamente "dark mode", puedo hacer una versión específica con fondos mucho más oscuros.
