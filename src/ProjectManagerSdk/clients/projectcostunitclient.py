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
from ProjectManagerSdk.models.projectcostunitcreatedto import ProjectCostUnitCreateDto
from ProjectManagerSdk.models.projectcostunitdetaildto import ProjectCostUnitDetailDto
from ProjectManagerSdk.models.projectcostunitupdatedto import ProjectCostUnitUpdateDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostUnitClient:
    """
    API methods related to ProjectCostUnit
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def retrieve_project_cost_units(self) -> AstroResult[List[ProjectCostUnitDetailDto]]:
        """
        Retrieves every cost unit in the workspace, ordered by name,
        with whether each is the default, the resource default (Hour) or
        a system unit (Each and Hour). A workspace is given its initial
        units the first time they are retrieved.

        Parameters
        ----------
        """
        path = "/api/data/project-costs/units"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostUnitDetailDto, data=dict))
            return AstroResult[List[ProjectCostUnitDetailDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostUnitDetailDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def create_project_cost_unit(self, body: ProjectCostUnitCreateDto) -> AstroResult[ProjectCostUnitDetailDto]:
        """
        Creates a cost unit in the workspace. Only Name is required, and
        it must not match another unit's name, ignoring case. A new unit
        isn't the default unless asked to be; making it the default
        takes the role from the unit that held it.

        Parameters
        ----------
        body : ProjectCostUnitCreateDto
            The data used to create the unit
        """
        path = "/api/data/project-costs/units"
        queryParams = {}
        result = self.client.send_request("POST", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostUnitDetailDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostUnitDetailDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostUnitDetailDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def update_project_cost_unit(self, unitId: str, body: ProjectCostUnitUpdateDto) -> AstroResult[ProjectCostUnitDetailDto]:
        """
        Renames a cost unit, or makes it the default. Only the values
        sent are changed. Making a unit the default takes the role from
        the unit that held it; costs keep their units. Each and Hour
        can't be renamed, but either can be made the default.

        Parameters
        ----------
        unitId : str
            The unique identifier of the unit
        body : ProjectCostUnitUpdateDto
            The values to change
        """
        path = f"/api/data/project-costs/units/{unitId}"
        queryParams = {}
        result = self.client.send_request("PUT", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostUnitDetailDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostUnitDetailDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostUnitDetailDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def delete_project_cost_unit(self, unitId: str) -> AstroResult[object]:
        """
        Deletes a cost unit. Every cost in it, on any Project, moves to
        the default unit. If the unit was the default, the role returns
        to Each and the costs move there. Each and Hour can't be
        deleted.

        Parameters
        ----------
        unitId : str
            The unique identifier of the unit
        """
        path = f"/api/data/project-costs/units/{unitId}"
        queryParams = {}
        result = self.client.send_request("DELETE", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
