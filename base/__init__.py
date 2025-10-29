from flask import Flask, render_template
from datetime import datetime
from flask_bcrypt import Bcrypt
from base.config.mysqlconection import connectToMySQL

# definir el filtro de fechas
def format_date(value, format='%Y-%m-%d'):
    if isinstance(value, str):
        value = datetime.strptime(value, '%Y-%m-%d')
    return value.strftime(format)


def create_app():
    app = Flask(__name__)

    app.config.from_mapping(
        SECRET_KEY='dev',
        DEBUG=True,
    )

    # Inicializar extensiones
    bcrypt = Bcrypt()
    bcrypt.init_app(app)

    # registrar blueprints
    from base.controllers.usuarios import bp as usuarios_bp
    app.register_blueprint(usuarios_bp)
    from base.controllers.peliculas import bp as visitas_bp
    app.register_blueprint(visitas_bp)

    # asegurar tabla visitas
    try:
        connectToMySQL('certificacion_jade_rojas').query_db(
            """
            CREATE TABLE IF NOT EXISTS `visitas` (
            `id` INT NOT NULL AUTO_INCREMENT,
            `nombre` VARCHAR(150) NOT NULL,
            `director` VARCHAR(150) NOT NULL,
            `fecha_estreno` DATE NOT NULL,
            `sinopsis` TEXT NULL,
            `usuario_id` INT NOT NULL,
            `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
            `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            PRIMARY KEY (`id`),
            INDEX `fk_visitas_usuarios_idx` (`usuario_id` ASC),
            CONSTRAINT `fk_visitas_usuarios`
                FOREIGN KEY (`usuario_id`) REFERENCES `usuarios` (`id`) ON DELETE CASCADE
            ) ENGINE = InnoDB DEFAULT CHARACTER SET = utf8mb3;
            """
        )
        # No es necesario forzar un ALTER: la tabla ya se crea arriba con la columna `sinopsis`.
        # Si en algún entorno se necesita añadir columnas condicionalmente, usar
        # ALTER TABLE ... ADD COLUMN IF NOT EXISTS `sinopsis` ... (MySQL >= 8.0.16)
        # o comprobar la información del esquema antes de alterar.
    except Exception:
        pass

    app.add_template_filter(format_date, 'format_date')

    @app.route('/')
    def index():
        return render_template('auth.html')

    return app
    

    return app