#!/usr/bin/env python3
"""
Aurora Robotics Core 2 Workshop
Author: Ibrahim Abdulwahab
Description: A ROS2 Node acting as a Subscriber (Listener), listening for
             incoming string packets on a designated topic.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class ListenerNode(Node):
    def __init__(self):
        # Initialize the base Node class with the name 'listener'
        super().__init__('listener')
        
        # Create a subscription to listen for String messages on the 'chatter' topic.
        # Every time a message is published here, 'listener_callback' is fired.
        self.subscription = self.create_subscription(
            String,
            'chatter',
            self.listener_callback,
            10)
        self.subscription  # Prevent compiler warning for an unused variable

    def listener_callback(self, msg):
        # Process and print out the message content data field upon receipt
        self.get_logger().info(f'I heard: "{msg.data}"')

def main(args=None):
    # Initialize the rclpy communication context
    rclpy.init(args=args)
    
    # Instantiate our custom Listener Node
    listener_node = ListenerNode()
    
    try:
        # Spin the node to process incoming queue/callback events
        rclpy.spin(listener_node)
    except KeyboardInterrupt:
        pass
    finally:
        # Clean up resources elegantly on exit
        listener_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()