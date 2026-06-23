#!/usr/bin/env python3
"""
Aurora Robotics Core 2 Workshop
Author: Ibrahim Abdulwahab
Description: A ROS2 Node that acts as a Publisher (Talker), broadcasting
             sequential string data over a designated topic.
"""

import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class TalkerNode(Node):
    def __init__(self):
        # Initialize the base Node class with the node name 'talker'
        super().__init__('talker')
        
        # Create a publisher that broadcasts String messages over the 'chatter' topic.
        # The integer '10' represents the Quality of Service (QoS) history depth (queue size).
        self.publisher_ = self.create_publisher(String, 'chatter', 10)
        
        # Define the execution period of the timer (1.0 second)
        timer_period = 1.0  
        
        # Create a timer that triggers the 'timer_callback' method periodically
        self.timer = self.create_timer(timer_period, self.timer_callback)
        
        # Internal counter to keep track of published message indices
        self.msg_counter = 0

    def timer_callback(self):
        # Instantiate a new empty String message object
        msg = String()
        
        # Populate the data field with our payload
        msg.data = f'Aurora Core 2: Sending packet {self.msg_counter}'
        
        # Publish the message payload to the DDS middle layer
        self.publisher_.publish(msg)
        
        # Log the action clearly in the console for monitoring
        self.get_logger().info(f'Publishing: "{msg.data}"')
        
        # Increment message index counter
        self.msg_counter += 1

def main(args=None):
    # Initialize the rclpy communication context
    rclpy.init(args=args)
    
    # Instantiate our custom Talker Node
    talker_node = TalkerNode()
    
    try:
        # Keep the node active and responsive to timer events (spinning)
        rclpy.spin(talker_node)
    except KeyboardInterrupt:
        pass
    finally:
        # Explicitly clean up resources and shutdown context on termination
        talker_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()