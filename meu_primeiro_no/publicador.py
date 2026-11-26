import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Publicador(Node):

    def __init__(self):
        super().__init__('publicador')

        self.publisher_ = self.create_publisher(
            String,
            'mensagem',
            10
        )

        self.contador = 0

        self.timer = self.create_timer(
            0.5,
            self.publicar_mensagem
        )

    def publicar_mensagem(self):

        msg = String()

        msg.data = f'Meu primeiro drone ROS 2'

        self.publisher_.publish(msg)

        self.get_logger().info(
            f'Publicando: "{msg.data}"'
        )

        self.contador += 1


def main(args=None):

    rclpy.init(args=args)

    node = Publicador()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
