from setuptools import find_packages, setup

package_name = 'meu_primeiro_no'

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
    description='Meu primeiro pacote ROS 2 em Py',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
		'publicador = meu_primeiro_no.publicador:main',
		'assinante = meu_primeiro_no.assinante:main',
        ],
    },
)
