from base.config.mysqlconection import connectToMySQL


class Pelicula:
	def __init__(self, data):
		self.id = data['id']
		self.nombre = data['nombre']
		self.director = data['director']
		self.fecha_estreno = data['fecha_estreno']
		self.sinopsis = data.get('sinopsis')
		self.usuario_id = data['usuario_id']
		self.created_at = data['created_at']
		self.updated_at = data['updated_at']

	@classmethod
	def crear(cls, form):
		query = (
			"INSERT INTO visitas (nombre, director, fecha_estreno, sinopsis, usuario_id, created_at, updated_at) "
			"VALUES (%(nombre)s, %(director)s, %(fecha_estreno)s, %(sinopsis)s, %(usuario_id)s, NOW(), NOW());"
		)
		new_id = connectToMySQL('certificacion_jade_rojas').query_db(query, form)
		return new_id

	@classmethod
	def obtener_por_id(cls, data):
		query = "SELECT * FROM visitas WHERE id = %(id)s;"
		results = connectToMySQL('certificacion_jade_rojas').query_db(query, data)
		if results:
			return cls(results[0])
		return None

	@classmethod
	def listar_por_usuario(cls, data):
		query = (
			"SELECT * FROM visitas WHERE usuario_id = %(usuario_id)s ORDER BY created_at DESC;"
		)
		results = connectToMySQL('certificacion_jade_rojas').query_db(query, data)
		return [cls(row) for row in results] if results else []

	@classmethod
	def listar_todas_con_usuario(cls):
		query = (
			"SELECT v.*, u.nombre as usuario_nombre, u.apellido as usuario_apellido "
			"FROM visitas v "
			"LEFT JOIN usuarios u ON v.usuario_id = u.id "
			"ORDER BY v.created_at DESC;"
		)
		results = connectToMySQL('certificacion_jade_rojas').query_db(query)
		visitas = []
		if results:
			for row in results:
				visita = cls(row)
				# Agregar información del usuario
				visita.usuario_nombre = row.get('usuario_nombre', 'Usuario desconocido')
				visita.usuario_apellido = row.get('usuario_apellido', '')
				visitas.append(visita)
		return visitas

	@classmethod
	def actualizar(cls, form):
		query = (
			"UPDATE visitas SET nombre=%(nombre)s, director=%(director)s, fecha_estreno=%(fecha_estreno)s, sinopsis=%(sinopsis)s, updated_at=NOW() "
			"WHERE id=%(id)s;"
		)
		return connectToMySQL('certificacion_jade_rojas').query_db(query, form)

	@classmethod
	def borrar(cls, data):
		query = "DELETE FROM visitas WHERE id = %(id)s;"
		return connectToMySQL('certificacion_jade_rojas').query_db(query, data)


