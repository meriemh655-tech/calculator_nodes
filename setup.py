from setuptools import find_packages, setup

package_name = 'calculator_nodes'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='ton_nom',
    maintainer_email='ton@email.com',
    description='Calculator Nodes ROS2',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'calc_server = calculator_nodes.calc_server:main',
            'calc_client = calculator_nodes.calc_client:main',
        ],
    },
)
