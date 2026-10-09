from setuptools import find_packages, setup

package_name = 'taskone'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='vipul',
    maintainer_email='vipulponnappa@gmail.com',
    description='Node package for publisher/subscriber for task3_q1',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'publisher = taskone.publisher:main',
            'subscriber = taskone.subscriber:main',
        ],
    },
)
