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
class ProjectCostUnitDetailDto:
    """
    A workspace unit of measure for project costs, with the roles it
    holds in the workspace. Returned by the unit endpoints for the unit
    picker and editor; a cost's own unit carries only its id and name.
    """

    id: str | None = None
    """
    The unique identifier of the unit.
    """

    name: str | None = None
    """
    The name of the unit.
    """

    isDefault: bool | None = None
    """
    True if this is the unit a cost gets when it's created without one.
    Exactly one unit in the workspace is the default.
    """

    isResourceDefault: bool | None = None
    """
    True if this is the unit resource costs are measured in. Always
    Hour: the role can't be moved.
    """

    isSystem: bool | None = None
    """
    True for Each and Hour, which every workspace has. They can't be
    renamed or deleted, but either can be made the default. When the
    unit holding the default is deleted, the role returns to Each.
    """


