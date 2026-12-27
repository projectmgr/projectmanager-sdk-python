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


from ProjectManagerSdk.models.projectcostcategorydto import ProjectCostCategoryDto
from ProjectManagerSdk.models.projectcostcommentdto import ProjectCostCommentDto
from ProjectManagerSdk.models.projectcostfiledto import ProjectCostFileDto
from ProjectManagerSdk.models.projectcostresourcedto import ProjectCostResourceDto
from ProjectManagerSdk.models.projectcosttagdto import ProjectCostTagDto
from ProjectManagerSdk.models.projectcosttaskdto import ProjectCostTaskDto
from ProjectManagerSdk.models.projectcostunitdto import ProjectCostUnitDto
from typing import List
import dataclasses

@dataclasses.dataclass
class ProjectCostDto:
    """
    A cost on a Project: a planned or actual amount, optionally on one
    of the project's tasks. The related unit, category, task, person,
    tags, comments and files are given by id, or are left out. Each can
    be included in full as an expansion; an expansion that wasn't
    requested is left out of the response. The numbers of comments and
    files are always included.
    """

    id: str | None = None
    """
    The unique identifier of this cost.
    """

    projectId: str | None = None
    """
    The unique identifier of the project this cost belongs to.
    """

    costType: str | None = None
    """
    Planned or Actual.
    """

    costSource: str | None = None
    """
    ItemisedCost for a cost entered by a user, or ResourceCost for one
    that comes from a person's allocations or timesheets.
    """

    name: str | None = None
    """
    The name of this cost.
    """

    description: str | None = None
    """
    A description of this cost, in Markdown. Empty when the cost has
    none.
    """

    quantity: float | None = None
    """
    How many units this cost is for.
    """

    unitId: str | None = None
    """
    The unique identifier of the cost unit.
    """

    unitCost: float | None = None
    """
    The cost of one unit.
    """

    totalCost: float | None = None
    """
    Quantity multiplied by Unit Cost, rounded to two decimal places.
    """

    categoryId: str | None = None
    """
    The unique identifier of the cost category.
    """

    taskId: str | None = None
    """
    The unique identifier of the task this cost belongs to, or null for
    a cost on the project itself.
    """

    resourceId: str | None = None
    """
    The unique identifier of the person this cost is for, if any.
    """

    costDate: str | None = None
    """
    The date of this cost.
    """

    isBillable: bool | None = None
    """
    True if this cost can be billed to the customer.
    """

    isReimbursable: bool | None = None
    """
    True if this cost should be reimbursed to whoever paid it.
    """

    createBy: str | None = None
    """
    The unique identifier of the user who created this cost.
    """

    createDate: str | None = None
    """
    When this cost was created.
    """

    modifyBy: str | None = None
    """
    The unique identifier of the user who last changed this cost.
    """

    modifyDate: str | None = None
    """
    When this cost was last changed.
    """

    commentCount: int | None = None
    """
    The number of comments on this cost. Always included, whether or not
    the comments are.
    """

    fileCount: int | None = None
    """
    The number of files attached to this cost. Always included, whether
    or not the files are.
    """

    unit: ProjectCostUnitDto | None = None
    """
    The cost unit. Only included with the `unit` expansion.
    """

    category: ProjectCostCategoryDto | None = None
    """
    The cost category. Only included with the `category` expansion.
    """

    tags: List[ProjectCostTagDto] | None = None
    """
    The workspace tags on this cost, with their names and colors. Only
    included with the `tags` expansion.
    """

    files: List[ProjectCostFileDto] | None = None
    """
    The files attached to this cost. Only included with the `files`
    expansion.
    """

    comments: List[ProjectCostCommentDto] | None = None
    """
    The comments on this cost, oldest first. Only included with the
    `comments` expansion.
    """

    task: ProjectCostTaskDto | None = None
    """
    The task this cost belongs to, if any. Only included with the `task`
    expansion.
    """

    resource: ProjectCostResourceDto | None = None
    """
    The person this cost is for, if any. Only included with the
    `resource` expansion.
    """


