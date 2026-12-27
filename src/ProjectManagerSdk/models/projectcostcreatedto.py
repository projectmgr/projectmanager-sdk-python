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


from typing import List
import dataclasses

@dataclasses.dataclass
class ProjectCostCreateDto:
    """
    The data used to create an itemised cost on a Project. Only Name is
    required. Every other value has a default: Type is Planned, Quantity
    is 1, Unit Cost is 0, Date is today, and Unit and Category are the
    workspace's defaults. Tags, comments and files are added after the
    cost is created.
    """

    costType: str | None = None
    """
    Planned or Actual. Defaults to Planned.
    """

    name: str | None = None
    """
    The name of this cost, up to 250 characters. Required.
    """

    description: str | None = None
    """
    A description of this cost, in Markdown. It is stored exactly as
    sent.
    """

    quantity: float | None = None
    """
    How many units this cost is for, from 0 to 99,999 with up to two
    decimal places. Defaults to 1.
    """

    unitId: str | None = None
    """
    The unique identifier of the cost unit. Defaults to the workspace's
    default unit.
    """

    unitCost: float | None = None
    """
    The cost of one unit, from -90,000,000,000,000 to 90,000,000,000,000
    with up to two decimal places. Defaults to 0. Quantity × Unit Cost,
    rounded to two decimal places, must be within the same range.
    """

    categoryId: str | None = None
    """
    The unique identifier of the cost category. Defaults to the
    workspace's default category.
    """

    taskId: str | None = None
    """
    The unique identifier of the task this cost belongs to. It must be a
    task in this project, which can be a summary task. Leave it empty
    for a cost on the project itself.
    """

    resourceId: str | None = None
    """
    The unique identifier of the person this cost is for: any Resource
    in the workspace. It is a label only and doesn't change the unit
    cost.
    """

    costDate: str | None = None
    """
    The date of this cost. Defaults to today.
    """

    isBillable: bool | None = None
    """
    True if this cost can be billed to the customer.
    """

    isReimbursable: bool | None = None
    """
    True if this cost should be reimbursed to whoever paid it.
    """


