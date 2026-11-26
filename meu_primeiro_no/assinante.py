import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Assinante(Node):

    def __init__(self):
        super().__init__('assinante')

        self.subscription = self.create_subscription(
            String,
            'mensagem',
            self.receber_mensagem,
            10
        )

    def receber_mensagem(self, msg):

        self.get_logger().info(
            f'DADO RECEBIDO: "{msg.data}"'
        )


def main(args=None):

    rclpy.init(args=args)

    node = Assinante()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
