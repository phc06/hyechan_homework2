import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class HyechanServer(Node):
    def __init__(self):
        super().__init__('HyechanServer')
        # 서비스 생성: 이름은 'multiply_two_ints'로 설정
        self.srv = self.create_service(AddTwoInts, 'multiply_two_ints', self.multiply_callback)
        self.get_logger().info('HyechanServer is ready via AddTwoInts (Multiplication).')

    def multiply_callback(self, request, response):
        # 요청받은 두 수(a, b)를 곱해서 response.sum에 저장
        # (AddTwoInts 형식을 빌려쓰므로 변수명이 sum이지만 실제 값은 곱셈 결과입니다)
        response.sum = request.a * request.b
        self.get_logger().info(f'Incoming request: {request.a} * {request.b}')
        self.get_logger().info(f'Sending back response: {response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)
    node = HyechanServer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
