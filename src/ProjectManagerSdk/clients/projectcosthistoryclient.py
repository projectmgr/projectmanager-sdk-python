#
# ProjectManager API for Python
#
# (c) ProjectManager.com, Inc.
#
# For the full copyright and license information, please view the LICENSE
# file that was distributed with this source code.
#
# @author     ProjectManager.com <support@projectmanager.com>
# @copyright  ProjectManager.com, Inc.
# @link       https://github.com/projectmgr/projectmanager-sdk-python
#

from ProjectManagerSdk.models.astroresult import AstroResult
from ProjectManagerSdk.models.entityhistorydto import EntityHistoryDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostHistoryClient:
    """
    API methods related to ProjectCostHistory
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def retrieve_project_cost_history(self, projectCostId: str) -> AstroResult[List[EntityHistoryDto]]:
        """
        Retrieve the history of a cost, newest change first. Names are
        shown as they were when each change was made, so a unit,
        category, task or person renamed or deleted since still reads as
        it did. A closed Project's cost history can still be retrieved.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        """
        path = f"/api/data/project-costs/{projectCostId}/history"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=EntityHistoryDto, data=dict))
            return AstroResult[List[EntityHistoryDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[EntityHistoryDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
