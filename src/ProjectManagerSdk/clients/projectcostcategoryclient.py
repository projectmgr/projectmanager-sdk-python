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
from ProjectManagerSdk.models.projectcostcategorycreatedto import ProjectCostCategoryCreateDto
from ProjectManagerSdk.models.projectcostcategorydetaildto import ProjectCostCategoryDetailDto
from ProjectManagerSdk.models.projectcostcategoryupdatedto import ProjectCostCategoryUpdateDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostCategoryClient:
    """
    API methods related to ProjectCostCategory
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def retrieve_project_cost_categories(self) -> AstroResult[List[ProjectCostCategoryDetailDto]]:
        """
        Retrieves every cost category in the workspace, ordered by name,
        with whether each is the default, the resource default or No
        Category. A workspace is given its initial categories the first
        time they are retrieved.

        Parameters
        ----------
        """
        path = "/api/data/project-costs/categories"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostCategoryDetailDto, data=dict))
            return AstroResult[List[ProjectCostCategoryDetailDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostCategoryDetailDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def create_project_cost_category(self, body: ProjectCostCategoryCreateDto) -> AstroResult[ProjectCostCategoryDetailDto]:
        """
        Creates a cost category in the workspace. Only Name is required,
        and it must not match another category's name, ignoring case. A
        new category is grey and holds neither default unless asked to;
        making it a default takes the role from the category that held
        it.

        Parameters
        ----------
        body : ProjectCostCategoryCreateDto
            The data used to create the category
        """
        path = "/api/data/project-costs/categories"
        queryParams = {}
        result = self.client.send_request("POST", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostCategoryDetailDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostCategoryDetailDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostCategoryDetailDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def update_project_cost_category(self, categoryId: str, body: ProjectCostCategoryUpdateDto) -> AstroResult[ProjectCostCategoryDetailDto]:
        """
        Renames or recolours a cost category, or makes it the default or
        the resource default. Only the values sent are changed. Making a
        category a default takes the role from the category that held
        it; costs keep their categories. No Category can't be renamed,
        but can be recoloured and made either default.

        Parameters
        ----------
        categoryId : str
            The unique identifier of the category
        body : ProjectCostCategoryUpdateDto
            The values to change
        """
        path = f"/api/data/project-costs/categories/{categoryId}"
        queryParams = {}
        result = self.client.send_request("PUT", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostCategoryDetailDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostCategoryDetailDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostCategoryDetailDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def delete_project_cost_category(self, categoryId: str) -> AstroResult[object]:
        """
        Deletes a cost category. Every cost in it, on any Project, moves
        to No Category, and so does the default or resource default if
        the category held one. No Category can't be deleted.

        Parameters
        ----------
        categoryId : str
            The unique identifier of the category
        """
        path = f"/api/data/project-costs/categories/{categoryId}"
        queryParams = {}
        result = self.client.send_request("DELETE", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
