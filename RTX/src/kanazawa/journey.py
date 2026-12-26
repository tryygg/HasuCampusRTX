"""Build each field-trip stop into its own stream. Run with a directory, followed by optional scene ids."""
from pathlib import Path
import importlib
import sys

MODULES = {
    'venues':'ice library apina',
    'workshops':'yuzen koya katani kurumi toan akaneya fushin',
    'market':'hirai maki ootsuka ritsuka',
    'food':'teraoka hakuro moromi oshizushi yanagi murakami hachiban kanazawaya ukeian',
    'stay':'chaya yunokuni hamazuru',
    'streetside':'nishi nagamachi tatemachi',
    'souvenir':'yaoyorozu gamers nazoya',
    'gardens':'gyokusen',
    'castle':'ishikawa',
    'sanctuary':'oyama',
    'memorial':'meiji',
    'temple':'myoryuji',
    'saigawa':'saigawa',
    'masuho':'masuho',
    'ohno':'ohno karakuri',
    'aquarium':'aquarium',
    'tedori':'tedori',
}
SCENES = {key: mod for mod,ids in MODULES.items() for key in ids.split()}


def make(key, out):
    from fieldwork import finish
    b = getattr(importlib.import_module(SCENES[key]),key)()
    if b.key!=key:
        raise ValueError((b.key,key))
    finish(b, out)


if __name__=='__main__':
    if len(sys.argv)<2:
        sys.exit('python journey.py OUTPUT [scene ...]')
    for key in (sys.argv[2:] or SCENES):
        make(key,Path(sys.argv[1]))
