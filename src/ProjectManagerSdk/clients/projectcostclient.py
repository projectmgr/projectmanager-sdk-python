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
from ProjectManagerSdk.models.projectcostcreatedto import ProjectCostCreateDto
from ProjectManagerSdk.models.projectcostdto import ProjectCostDto
from ProjectManagerSdk.models.projectcostupdatedto import ProjectCostUpdateDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostClient:
    """
    API methods related to ProjectCost
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def query_project_costs(self, projectId: str, filter: str, sort: str, include: str, page: int, pageSize: int) -> AstroResult[List[ProjectCostDto]]:
        """
        Retrieve the costs of the specified Project: the costs entered
        on the Project and its Tasks, and the resource costs that come
        from people's allocations and timesheets. A closed Project's
        costs can still be retrieved. To retrieve the costs of one Task,
        filter by its `taskId`. Each cost carries the ids of its unit,
        category, Task and person, and its numbers of comments and
        files. The related objects themselves can be included with the
        `include` parameter. The `QueryProjectCosts` API uses
        Gridify-style querying. For a full description of query rules,
        see [Querying Tutorial](https://developer.projectmanager.com/getting-started/querying-tutorial).
        When querying for costs, you can use filters, sorting,
        pagination, and you can also request additional data to be
        included in the API result. The QueryProjectCosts API returns a
        maximum of 1000 results per request as a single page. To
        retrieve all costs for a Project, you must fetch pages starting
        with the number 1 until a page has fewer costs than the page
        size.

        Parameters
        ----------
        projectId : str
            The unique identifier of the Project
        filter : str
            A Gridify formatted filter used to search by `name`,
            `costType`, `costSource`, `resourceId`, `costDate`,
            `categoryId`, `taskId`, `isBillable`, `isReimbursable`
            and/or `tagId`. `name` is matched case-insensitively.
            `costType` is `Planned` or `Actual`, and `costSource` is
            `ItemisedCost` or `ResourceCost`. `costDate` is a date in
            the form `yyyy-MM-dd`. `taskId` matches the costs on that
            Task; `taskId=null` matches the costs on the Project itself,
            and `taskId!=null` the costs on any Task. `tagId` matches
            costs that have that tag.
        sort : str
            A Gridify formatted ordering used to sort by `name`,
            `costType`, `costSource`, `costDate`, `quantity`,
            `unitCost`, `totalCost`, `unit.name`, `category.name`,
            `isBillable`, `isReimbursable`, `createDate`, `modifyDate`
            and/or `id`. Defaults to `costDate asc`. Costs that sort the
            same are always in order of `id`, so pages are stable.
        include : str
            A comma separated list of additional data to include in each
            result: `unit`, `category`, `tags`, `files`, `comments`,
            `task` and/or `resource`. Nothing is included by default.
            The numbers of comments and files are always included.
        page : int
            The page number to retrieve, starting at 1. Defaults to 1.
        pageSize : int
            The number of costs, no less than 1 or more than 1000, per
            page. Defaults to 1000.
        """
        path = f"/api/data/project-costs/projects/{projectId}"
        queryParams = {}
        if filter:
            queryParams['filter'] = filter
        if sort:
            queryParams['sort'] = sort
        if include:
            queryParams['include'] = include
        if page:
            queryParams['page'] = page
        if pageSize:
            queryParams['pageSize'] = pageSize
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostDto, data=dict))
            return AstroResult[List[ProjectCostDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def create_project_cost(self, projectId: str, body: ProjectCostCreateDto) -> AstroResult[ProjectCostDto]:
        """
        Creates an itemised cost on the specified Project. Only Name is
        required. Type defaults to Planned, Quantity to 1, Unit Cost to
        0, Date to today, and Unit and Category to the workspace's
        defaults. A cost can be on one of the Project's Tasks, a summary
        Task included, and can name a person in the workspace. Tags,
        comments and files are added once the cost exists. Requires edit
        access to the Project. The created cost is returned with every
        expansion: its unit, category, tags, files, comments, task and
        person.

        Parameters
        ----------
        projectId : str
            The unique identifier of the Project
        body : ProjectCostCreateDto
            The data used to create the cost
        """
        path = f"/api/data/project-costs/projects/{projectId}"
        queryParams = {}
        result = self.client.send_request("POST", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def retrieve_project_cost(self, projectCostId: str) -> AstroResult[ProjectCostDto]:
        """
        Retrieves a single cost by its unique identifier: a cost entered
        on a Project or one of its Tasks, or a resource cost that comes
        from a person's allocations or timesheets. A cost on a closed
        Project can still be retrieved. The cost is returned with every
        expansion: its unit, category, tags, files, comments, task and
        person, and its numbers of comments and files.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        """
        path = f"/api/data/project-costs/{projectCostId}"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def update_project_cost(self, projectCostId: str, body: ProjectCostUpdateDto) -> AstroResult[ProjectCostDto]:
        """
        Updates a cost. On a resource cost, whose values come from its
        person's allocations or time, only the category, billable and
        reimbursable can be changed; any other value sent must be the
        one it already has. Only the values sent are changed; anything
        left out keeps its current value. Changing the Task moves the
        cost to another of its Project's Tasks, which can be a summary
        Task. Send the Task as null to move the cost to the Project
        itself, the person as null to remove them, and an empty
        description to remove it. A cost's type can't be changed, and
        its tags, comments and files are managed separately. Requires
        edit access to the cost's Project, which can't be closed. The
        updated cost is returned with every expansion: its unit,
        category, tags, files, comments, task and person.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        body : ProjectCostUpdateDto
            The values to change
        """
        path = f"/api/data/project-costs/{projectCostId}"
        queryParams = {}
        result = self.client.send_request("PUT", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def delete_project_cost(self, projectCostId: str) -> AstroResult[object]:
        """
        Deletes an itemised cost. Resource costs can't be deleted here:
        they come and go with people's allocations and timesheets.
        Restoring an earlier version of the Project brings a deleted
        cost back. Requires edit access to the cost's Project, which
        can't be closed.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        """
        path = f"/api/data/project-costs/{projectCostId}"
        queryParams = {}
        result = self.client.send_request("DELETE", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
