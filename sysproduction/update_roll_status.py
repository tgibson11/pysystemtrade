from sysproduction.interactive_update_roll_status import (
    interactive_update_roll_status,
    update_roll_status_full_auto,
)

from sysdata.data_blob import dataBlob
from sysproduction.reporting.api import reportingApi


class updateRollStatus(object):
    def __init__(self, data: dataBlob):
        self.data = data

    def update_roll_status(self):
        data = self.data
        api = reportingApi(data)
        update_roll_status_full_auto(api, data, interactive=False)


if __name__ == "__main__":
    interactive_update_roll_status()
