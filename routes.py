from flask import Blueprint, request, jsonify
from models import db, Usuario, Producto
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

api_bp = Blueprint("api", __name__)


# REGISTRAR USUARIO
@api_bp.route("/usuarios/registrar", methods=["POST"])
def registrar_usuario():

    data = request.get_json()

    password_hash = generate_password_hash(data["password"])

    usuario = Usuario(
        username=data["username"],
        password_hash=password_hash,
        rol=data.get("rol", "Operario")
    )

    db.session.add(usuario)
    db.session.commit()

    return jsonify(usuario.serializar()), 201


# LOGIN
@api_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    usuario = Usuario.query.filter_by(username=data["username"]).first()

    if usuario and check_password_hash(usuario.password_hash, data["password"]):

        token = create_access_token(identity=usuario.username)

        return jsonify({
            "token": token,
            "rol": usuario.rol
        }), 200

    return jsonify({"error": "Credenciales inválidas"}), 401


# CREAR PRODUCTO (SOLO ADMIN)
@api_bp.route("/productos", methods=["POST"])
@jwt_required()
def crear_producto():

    username = get_jwt_identity()

    user = Usuario.query.filter_by(username=username).first()

    if user.rol != "Admin":
        return jsonify({"error": "No autorizado"}), 403

    data = request.get_json()

    producto = Producto(
        nombre=data["nombre"],
        precio=data["precio"]
    )

    db.session.add(producto)
    db.session.commit()

    return jsonify(producto.serializar()), 201