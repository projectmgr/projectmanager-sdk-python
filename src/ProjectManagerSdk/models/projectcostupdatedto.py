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
class ProjectCostUpdateDto:
    """
    The changes to make to an itemised cost. Only the values sent are
    changed; anything left out keeps its current value. The task and the
    person can be cleared by sending them as null, and the description
    by sending it empty. A cost's type can't be changed, and its tags,
    comments and files are managed separately.
    """

    name: str | None = None
    """
    The name of this cost, up to 250 characters. It can't be empty.
    """

    description: str | None = None
    """
    A description of this cost, in Markdown. It is stored exactly as
    sent; send an empty description to remove it.
    """

    quantity: float | None = None
    """
    How many units this cost is for, from 0 to 99,999 with up to two
    decimal places.
    """

    unitId: str | None = None
    """
    The unique identifier of the cost unit.
    """

    unitCost: float | None = None
    """
    The cost of one unit, from -90,000,000,000,000 to 90,000,000,000,000
    with up to two decimal places. Quantity × Unit Cost, rounded to two
    decimal places, must be within the same range, with whichever of the
    two is not sent taken from the cost as it is.
    """

    categoryId: str | None = None
    """
    The unique identifier of the cost category.
    """

    taskId: str | None = None
    """
    The unique identifier of the task this cost belongs to. It must be a
    task in the cost's project, which can be a summary task. Send null
    to move the cost to the project itself.
    """

    resourceId: str | None = None
    """
    The unique identifier of the person this cost is for: any Resource
    in the workspace. It is a label only and doesn't change the unit
    cost. Send null to remove the person.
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


