
# Evaluacion independiente del clasificador con 30 mensajes.
# Este archivo no modifica las reglas del motor.

import unittest

from app.clasificador import clasificar_eco


# Cada elemento contiene idioma, mensaje y categoria esperada.
EJEMPLOS = [
    # Espanol
    ("Espanol", "feat: agregar inicio de sesion", "feat"),
    ("Espanol", "corrige error de autenticacion", "fix"),
    ("Espanol", "documenta instalacion del proyecto", "docs"),
    ("Espanol", "pruebas automaticas de acceso", "test"),
    ("Espanol", "actualiza configuracion general", "chore"),

    # Ingles
    ("Ingles", "feat: add user authentication", "feat"),
    ("Ingles", "fix: resolve login validation error", "fix"),
    ("Ingles", "update installation guide", "docs"),
    ("Ingles", "add automated tests", "test"),
    ("Ingles", "simplify database service", "refactor"),

    # Chino
    ("Chino", "feat: 添加登录功能", "feat"),
    ("Chino", "修复登录验证错误", "fix"),
    ("Chino", "docs: 更新安装说明", "docs"),
    ("Chino", "添加自动化测试", "test"),
    ("Chino", "重构数据库服务", "refactor"),

    # Ruso
    ("Ruso", "fix: исправить ошибку входа", "fix"),
    ("Ruso", "добавить новую функцию", "feat"),
    ("Ruso", "docs: обновить руководство", "docs"),
    ("Ruso", "добавить автоматические тесты", "test"),
    ("Ruso", "реорганизовать структуру проекта", "refactor"),

    # Arabe
    ("Arabe", "feat: إضافة تسجيل دخول المستخدم", "feat"),
    ("Arabe", "إصلاح خطأ تسجيل الدخول", "fix"),

    # Frances
    ("Frances", "fix: corriger erreur de connexion", "fix"),
    ("Frances", "documenter le guide d'installation", "docs"),

    # Portugues
    ("Portugues", "feat: adicionar autenticação de usuário", "feat"),
    ("Portugues", "corrigir erro de autenticação", "fix"),

    # Japones
    ("Japones", "test: ログイン機能のテストを追加", "test"),
    ("Japones", "ログインエラーを修正", "fix"),

    # Coreano
    ("Coreano", "chore: 프로젝트 의존성 업데이트", "chore"),
    ("Coreano", "로그인 오류 수정", "fix"),
]


class TestEvaluacionMultilingue(unittest.TestCase):

    def test_evaluar_30_mensajes(self):

        resultados = {}
        aciertos = 0

        print("\n========== EVALUACION MULTILINGUE ==========")

        for idioma, mensaje, esperado in EJEMPLOS:

            try:
                obtenido = clasificar_eco(mensaje)
            except Exception as error:
                obtenido = "ERROR: " + type(error).__name__

            correcto = obtenido == esperado

            if correcto:
                aciertos += 1

            if idioma not in resultados:
                resultados[idioma] = {
                    "aciertos": 0,
                    "total": 0
                }

            resultados[idioma]["total"] += 1

            if correcto:
                resultados[idioma]["aciertos"] += 1

            estado = "ACIERTO" if correcto else "ERROR"

            print(f"\n[{idioma}] {estado}")
            print(f"Mensaje: {mensaje}")
            print(f"Esperado: {esperado}")
            print(f"Obtenido: {obtenido}")

        total = len(EJEMPLOS)
        precision = (aciertos / total) * 100

        print("\n========== RESULTADO GENERAL ==========")
        print(f"Mensajes evaluados: {total}")
        print(f"Aciertos: {aciertos}")
        print(f"Errores: {total - aciertos}")
        print(f"Precision: {precision:.2f}%")

        print("\n========== RESULTADOS POR IDIOMA ==========")

        for idioma, datos in resultados.items():
            porcentaje = (
                datos["aciertos"] / datos["total"]
            ) * 100

            print(
                f"{idioma}: {datos['aciertos']}/"
                f"{datos['total']} ({porcentaje:.2f}%)"
            )

        print("========================================")

        # Verificamos que el conjunto tenga exactamente 30 mensajes.
        self.assertEqual(total, 30)


if __name__ == "__main__":
    unittest.main()
