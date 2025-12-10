import sys
import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class HyechanClient(Node):
    def __init__(self):
        super().__init__('HyechanClient')
        self.cli = self.create_client(AddTwoInts, 'multiply_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        self.req.a = a
        self.req.b = b
        self.future = self.cli.call_async(self.req)
        rclpy.spin_until_future_complete(self, self.future)
        return self.future.result()

def main(args=None):
    rclpy.init(args=args)

    # 실행 시 인자가 부족하면 안내 메시지 출력
    if len(sys.argv) != 3:
        print("Usage: ros2 run hyechan_homework2_pkg client <int_a> <int_b>")
        return

    client = HyechanClient()
    a = int(sys.argv[1])
    b = int(sys.argv[2])

    response = client.send_request(a, b)

    # 결과 출력 (AddTwoInts 타입을 썼으므로 필드명은 sum이지만 내용은 곱셈 결과)
    client.get_logger().info(f'Result of {a} * {b} = {response.sum}')

    client.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
