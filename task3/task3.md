# FMDV GTP'27

### Task 3- ROS2 Basics

##### Tasks:

###### Part 1:

In the third task for your Driverless Taskphase, you are expected to develop proficiency in ROS2. Start by installing Ubuntu.

On Windows, dual-boot Ubuntu 22.04 with a bootable USB or WSL. On Mac, install Parallels for running VMs, download the Ubuntu 22.04 iso image, and create a virtual machine in Parallels.



After a successful Ubuntu 22.04 installation, install ROS2 Humble from the documentation provided below. Choose deb packages as the installation method. Run all required commands, and the installation should go smoothly.



Next, go through the tutorials in the ROS2 Humble documentation; you are supposed to cover the following topics:

1. Beginner: CLI Tools

   * Configuring Environment
   * Using turtlesim, ROS 2, and rqt
   * Understanding Nodes
   * Understanding topics
   * Understanding services
   * Understanding parameters
   * Understanding actions
   * Using rqt\_console to view logs
   * Launching nodes



1. Beginner: Client Libraries

   * Using colcon to build packages
   * Creating a workspace
   * Creating a package
   * Writing a simple publisher/subscriber in Python/C++
   * Creating Custom msg and srv files
   * Implementing custom interfaces



Write a report in IEEE format covering the ROS2 computation graph, nodes, topics, services, actions, parameters, the difference between a topic and a service, and when you would use each, custom interfaces, colcon and workspace structure, and QoS settings. Explain both your solutions with your ROS graphs included. Submit as <YourName>\_ROS2Report\_DateOfSubmission.



###### Part 2:

Develop a solution for the following problems:

Q1)

Create a custom message called TaskOne that contains 2 float values (angVel and radius). Create a publisher and a subscriber. The publisher should take input from the user from the terminal for the angular velocity and radius of the wheel. This data should be published to a topic "/taskone".

The subscriber should subscribe to this topic. When it receives the data, it should calculate the longitudinal speed of the wheel. Print this calculated speed in the terminal.

Upload your node package and msg package to the GitHub repo, and also upload a screenshot of the ROS Graph (rqt\_graph)



Q2) Create 3 different ROS2 Nodes.

Node 1 should publish a user-inputted string continuously, for example "AABAA", then "BACAB", and so on, on a topic. You must use a custom msg called RT2String, which contains one string

Node 2 should receive this string, check if it is a palindrome, and send either 1 (true) or 0 (false) to Node 3.

Node 3 should receive input from Node 2. If the input is 1, Node 3 should convey "Yes" to Node 2. If the input is 0, Node 3 should convey "No" to Node 2. Print the output on the terminal.

Upload all packages (including the msg file) and a screenshot of the ROS Graph (rqt\_graph)





##### Resources:

[ROS2-Humble: Installation Guide](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html)

[ROS2-Humble: Tutorials](https://docs.ros.org/en/humble/Tutorials/Beginner-CLI-Tools.html)

[Dual-Boot: Setup Guide](https://www.geeksforgeeks.org/techtips/setup-dual-boot-with-linux-and-windows)

[YouTube: Install ROS2 on Windows (with WSL2)](https://www.youtube.com/watch?si=BK8k4o9eczblK9Xi&v=F3n0SMAFheM&feature=youtu.be)



Start: 09/09/2026, 19:45

Deadline: 05/10/2026, 17:59

