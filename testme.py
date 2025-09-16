from ElevationAPIBatch import ElevationAPIBatch
import requests

E = ElevationAPIBatch()

E.read_input()
print('\n', E.locations, '\n')

try:
    E.send_batch()
except requests.HTTPError:
    pass

E.result = [{
            "latitude": 44.690172,
            "longitude": 4.806921,
            "elevation": 114.11919999948627},
            {
            "latitude": 42.701059,
            "longitude": 2.896646,
            "elevation": 39.394957439654924
            }
            ]

E.write_output()
