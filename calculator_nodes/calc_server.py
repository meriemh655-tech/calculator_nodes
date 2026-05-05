import rclpy
from rclpy.node import Node
from calculator_pkg.srv import Calc


class CalcServer(Node):

    def __init__(self):
        super().__init__('calc_server')
        self.srv = self.create_service(
            Calc,
            'calculate',
            self.handle_request
        )
        self.get_logger().info('=== Calculatrice Server demarre ===')
        self.get_logger().info('Operations disponibles : add  sub  mul  div')

    def handle_request(self, request, response):
        a = request.a
        b = request.b
        op = request.op.strip().lower()

        self.get_logger().info(
            f'Requete recue : {a} {op} {b}'
        )

        if op == 'add':
            response.result = a + b
            response.success = True
            response.message = f'{a} + {b} = {response.result}'

        elif op == 'sub':
            response.result = a - b
            response.success = True
            response.message = f'{a} - {b} = {response.result}'

        elif op == 'mul':
            response.result = a * b
            response.success = True
            response.message = f'{a} * {b} = {response.result}'

        elif op == 'div':
            if b == 0.0:
                response.result = 0.0
                response.success = False
                response.message = 'ERREUR : Division par zero impossible !'
            else:
                response.result = a / b
                response.success = True
                response.message = f'{a} / {b} = {response.result}'

        else:
            response.result = 0.0
            response.success = False
            response.message = f'ERREUR : Operation inconnue "{op}". Utilisez add sub mul div'

        self.get_logger().info(f'Reponse : {response.message}')
        return response


def main(args=None):
    rclpy.init(args=args)
    node = CalcServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
