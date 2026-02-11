from jinja2 import environment

def environment(**options):
    env = environment(**options)
    return env