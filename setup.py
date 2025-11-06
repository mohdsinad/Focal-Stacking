from setuptools import setup, find_packages

setup(
    name='focus_stack',
    version='0.1.0',
    description='A Python utility for focus stacking multiple images.',
    packages=find_packages(),
    install_requires=[
        # These should match requirements.txt
        'numpy',
        'opencv-python',
        'scipy',
    ],
    entry_points={
        'console_scripts': [
            # This makes 'focus-stack' available as a terminal command
            'focus-stack = focus_stack.__main__:main',
        ],
    },
    # The package is focus_stack, which contains __main__.py
    package_dir={'focus_stack': 'focus_stack'},
    # Include all files in the focus_stack directory
    package_data={'focus_stack': ['*']},
)