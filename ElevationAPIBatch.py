import csv
from dataclasses import dataclass
from datetime import datetime
import os
from pathlib import Path
import requests


@dataclass
class ElevationResult:
    name: str = ''
    GPS_East_lat: float = 0.0
    GPS_North_long: float = 0.0
    elevation: int = 0


class ElevationAPIBatch:
    """
        Class to get a set of elevation reading from coordinates using the (paid) ElevationAPI
    """
    APIendpoint = 'https://tessadem.com/api/elevation?key={}&mode={}&locations={}'
    MESSAGES = {
        400: "Bad Request: the request is malformed.",
        414: "Request-URI Too Long: the URL length must be less than 16,385 characters.",
        429: "Too Many Requests: the maximum number of requests per minute has been exceeded.",
        402: "Payment Required: your request balance is insufficient.",
        500: "Internal Server Error: an unexpected error has occurred."
    }

    def __init__(self, outputdir='C:\\temp', inputfile='input.csv'):
        self.outputdir = outputdir
        self.inputfile = inputfile
        self.locations = {}
        self.result = {}
        return

    def runme(self):
        """
        Input CSV file with named location and GPS coordinates.
        Submit as batch to ElevationAPI
        Receive result as JSON
        Write out as CSV with elevation
        """
        self.read_input()
        try:
            self.send_batch()
        except requests.HTTPError:
            return

        self.write_output()
        return

    def read_input(self) -> None:
        """
        """
        with open(self.inputfile, 'r', newline='', encoding='utf-8') as infile:
            payload = [i for i in infile.readline()]

        self.locations = "|".join(payload)

        return

    def send_batch(self) -> None:
        """
            rearrange payload input
        """
        resp = ''
        key = os.environ["APIKEY"]
        ep = str.format(self.APIendpoint, key, 'points', self.locations)
        resp = requests.get(ep)
        if not resp:
            print("FAILED")
            raise requests.HTTPError
        sc = resp.status_code
        if sc != 200:
            if sc not in self.MESSAGES.keys:
                resp.raise_for_status()
            else:
                print(self.MESSAGES[resp.statuscode])
                raise requests.HTTPError
        else:
            self.result = resp.json()["results"]
            # array of
            # {
            # "latitude": 44.690172,
            # "longitude": 4.806921,
            # "elevation": 114.11919999948627
            # },
        return

    def write_output(self) -> None:
        """
        """
        output_dialect = 'excel'    # may need to change to excel_tab if utf8 chars present
        file_suffix = ".csv"        # may need to change to tsv if excel-tab above
        encoding = 'utf-8'
        stamp = datetime.strftime(datetime.now(), '%Y_%m_%d_%H_%M_%S')
        outfile = 'ElevationBatchOutput'
        fn = str.format('{}_{}{}', outfile, stamp, file_suffix)
        out = Path.joinpath(Path(self.outputdir), Path(fn))
        fieldnames = list(ElevationResult().__dict__.keys())
        # write headers
        with out.open('w', newline='', encoding=encoding) as csvfile:
            outwriter = csv.DictWriter(csvfile, dialect=output_dialect,
                                       fieldnames=fieldnames,
                                       quoting=csv.QUOTE_NONNUMERIC)
            outwriter.writeheader()
            counter = 0
            for res in self.result:
                counter += 1
                outwriter.writerow({fieldnames[0]: counter,
                                    fieldnames[1]: res["latitude"],
                                    fieldnames[2]: res["longitude"],
                                    fieldnames[3]: res["elevation"]
                                    })

        return
