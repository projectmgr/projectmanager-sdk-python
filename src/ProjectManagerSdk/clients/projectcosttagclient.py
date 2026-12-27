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
from ProjectManagerSdk.models.namedto import NameDto
from ProjectManagerSdk.models.projectcosttagdto import ProjectCostTagDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostTagClient:
    """
    API methods related to ProjectCostTag
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def retrieve_project_cost_tags(self, projectCostId: str) -> AstroResult[List[ProjectCostTagDto]]:
        """
        Retrieve the Tags on a cost, by name. A closed Project's cost
        tags can still be retrieved.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        """
        path = f"/api/data/project-costs/{projectCostId}/tags"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostTagDto, data=dict))
            return AstroResult[List[ProjectCostTagDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostTagDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def replace_project_cost_tags(self, projectCostId: str, body: List[NameDto]) -> AstroResult[List[ProjectCostTagDto]]:
        """
        Replaces the Tags on a cost with the Tags named. Names are
        matched with the workspace's Tags ignoring case, and a name the
        workspace doesn't have yet becomes a new Tag. An empty list
        removes every Tag from the cost.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        body : List[NameDto]
            The names of the Tags the cost should have
        """
        path = f"/api/data/project-costs/{projectCostId}/tags"
        queryParams = {}
        bodyArray = []
        for item in body:
            bodyArray.append(remove_empty_elements(dataclasses.asdict(item)))
        result = self.client.send_request("POST", path, bodyArray, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostTagDto, data=dict))
            return AstroResult[List[ProjectCostTagDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostTagDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def add_project_cost_tags(self, projectCostId: str, body: List[NameDto]) -> AstroResult[List[ProjectCostTagDto]]:
        """
        Adds the Tags named to a cost, keeping the Tags it already has.
        Names are matched with the workspace's Tags ignoring case, and a
        name the workspace doesn't have yet becomes a new Tag.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        body : List[NameDto]
            The names of the Tags to add
        """
        path = f"/api/data/project-costs/{projectCostId}/tags"
        queryParams = {}
        bodyArray = []
        for item in body:
            bodyArray.append(remove_empty_elements(dataclasses.asdict(item)))
        result = self.client.send_request("PUT", path, bodyArray, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostTagDto, data=dict))
            return AstroResult[List[ProjectCostTagDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostTagDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def remove_project_cost_tags(self, projectCostId: str, body: List[NameDto]) -> AstroResult[List[ProjectCostTagDto]]:
        """
        Removes the Tags named from a cost. Names are matched ignoring
        case, and a name the cost doesn't have is ignored. The Tags
        themselves stay in the workspace.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        body : List[NameDto]
            The names of the Tags to remove
        """
        path = f"/api/data/project-costs/{projectCostId}/tags"
        queryParams = {}
        bodyArray = []
        for item in body:
            bodyArray.append(remove_empty_elements(dataclasses.asdict(item)))
        result = self.client.send_request("DELETE", path, bodyArray, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostTagDto, data=dict))
            return AstroResult[List[ProjectCostTagDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostTagDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
