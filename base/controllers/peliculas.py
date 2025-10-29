import functools
from flask import Blueprint, render_template, request, redirect, session, url_for, g, flash
from base.models.pelicula import Pelicula


bp = Blueprint('visitas', __name__, url_prefix='/visitas')


def login_requerido(view):
	@functools.wraps(view)
	def vista_envuelta(**kwargs):
		if g.user is None:
			return redirect(url_for('usuarios.login'))
		return view(**kwargs)

	return vista_envuelta


@bp.route('/nueva')
@login_requerido
def nueva(): 
	return render_template('visitas/form.html', pelicula=None)


@bp.route('', methods=['POST'])
@login_requerido
def crear():
	# Validaciones básicas
	nombre = (request.form.get('nombre') or '').strip()
	director = (request.form.get('director') or '').strip()
	fecha_estreno = (request.form.get('fecha_estreno') or '').strip()
	errors = []
	if not nombre:
		errors.append('El nombre es obligatorio')
	if not director:
		errors.append('El director es obligatorio')
	if not fecha_estreno:
		errors.append('La fecha de estreno es obligatoria')

	if errors:
		for e in errors:
			flash(e, 'visita')
		return render_template('visitas/form.html', pelicula=None)

	form = {
		'nombre': nombre,
		'director': director,
		'fecha_estreno': fecha_estreno,
		'sinopsis': (request.form.get('sinopsis') or '').strip() or None,
		'usuario_id': g.user.id
	}
	new_id = Pelicula.crear(form)
	flash('Visita creada correctamente', 'success')
	return redirect(url_for('usuarios.dashboard'))


@bp.route('/<int:pelicula_id>')
@login_requerido
def detalle(pelicula_id):
	pelicula = Pelicula.obtener_por_id({'id': pelicula_id})
	if not pelicula:
		flash('Visita no encontrada', 'warning')
		return redirect(url_for('usuarios.dashboard'))
	return render_template('visitas/detalle.html', pelicula=pelicula)


@bp.route('/<int:pelicula_id>/editar')
@login_requerido
def editar(pelicula_id):
	pelicula = Pelicula.obtener_por_id({'id': pelicula_id})
	if not pelicula:
		flash('Visita no encontrada', 'warning')
		return redirect(url_for('usuarios.dashboard'))
	# Permitir editar cualquier visita, sin restricción de usuario
	return render_template('visitas/form.html', pelicula=pelicula)


@bp.route('/<int:pelicula_id>', methods=['POST'])
@login_requerido
def actualizar(pelicula_id):
	pelicula = Pelicula.obtener_por_id({'id': pelicula_id})
	if not pelicula:
		flash('Visita no encontrada', 'warning')
		return redirect(url_for('usuarios.dashboard'))
	# Permitir actualizar cualquier visita, sin restricción de usuario
	# Validaciones básicas
	nombre = (request.form.get('nombre') or '').strip()
	director = (request.form.get('director') or '').strip()
	fecha_estreno = (request.form.get('fecha_estreno') or '').strip()
	errors = []
	if not nombre:
		errors.append('El nombre es obligatorio')
	if not director:
		errors.append('El director es obligatorio')
	if not fecha_estreno:
		errors.append('La fecha de estreno es obligatoria')

	if errors:
		for e in errors:
			flash(e, 'visita')
		# re-render con los datos actuales del objeto para mantener formato de fecha si existía
		return render_template('visitas/form.html', pelicula=pelicula)

	form = {
		'id': pelicula_id,
		'nombre': nombre,
		'director': director,
		'fecha_estreno': fecha_estreno,
		'sinopsis': (request.form.get('sinopsis') or '').strip() or None
	}
	Pelicula.actualizar(form)
	flash('Visita actualizada', 'success')
	return redirect(url_for('usuarios.dashboard'))


@bp.route('/<int:pelicula_id>/borrar', methods=['POST'])
@login_requerido
def borrar(pelicula_id):
	pelicula = Pelicula.obtener_por_id({'id': pelicula_id})
	if not pelicula:
		flash('Visita no encontrada', 'warning')
		return redirect(url_for('usuarios.dashboard'))
	# Permitir borrar cualquier visita, sin restricción de usuario
	Pelicula.borrar({'id': pelicula_id})
	flash('Visita eliminada', 'success')
	return redirect(url_for('usuarios.dashboard'))


