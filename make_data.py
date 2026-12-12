"""Export the nine deterministic initial maps and sensor observations."""
from pathlib import Path
import cv2
import numpy as np
from evaluate import SCENARIOS
from navigation import scene, sensor_image

def main():
    out=Path(__file__).resolve().parent/'data'; out.mkdir(exist_ok=True)
    for name in SCENARIOS:
        grid=scene(name); np.save(out/f'{name}_grid.npy',grid)
        if not cv2.imwrite(str(out/f'{name}_sensor.png'),sensor_image(grid,name=='noisy')):
            raise OSError(f'Cannot save {name}')
if __name__=='__main__': main()
