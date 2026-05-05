import sys
import rclpy
from rclpy.node import Node
from calculator_pkg.srv import Calc


class CalcClient(Node):

    def __init__(self):
        super().__init__('calc_client')
        self.client = self.create_client(Calc, 'calculate')

        self.get_logger().info('=== Calculatrice Client demarre ===')
        self.get_logger().info('Attente du serveur...')

        while not self.client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Serveur pas encore pret, on attend...')

        self.get_logger().info('Serveur connecte !')

    def send_request(self, a, b, op):
        request = Calc.Request()
        request.a = float(a)
        request.b = float(b)
        request.op = op

        self.get_logger().info(f'Envoi requete : {a} {op} {b}')
        future = self.client.call_async(request)
        rclpy.spin_until_future_complete(self, future)
        return future.result()


def main(args=None):
    rclpy.init(args=args)
    node = CalcClient()

    # Exemples de calculs
    operations = [
        (10.0, 5.0, 'add'),
        (10.0, 5.0, 'sub'),
        (10.0, 5.0, 'mul'),
        (10.0, 5.0, 'div'),
        (10.0, 0.0, 'div'),   # division par zero
        (9.0,  3.0, 'mod'),   # operation inconnue
    ]

    for a, b, op in operations:
        response = node.send_request(a, b, op)
        if response.success:
            node.get_logger().info(f'[OK]    {response.message}')
        else:
            node.get_logger().warn(f'[ERREUR] {response.message}')
        node.get_logger().info('---')

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
