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
class ProjectCostUnitUpdateDto:
    """
    The changes to make to a workspace unit of measure for project
    costs. Only the values sent change; anything left out keeps its
    current value.
    """

    name: str | None = None
    """
    The new name of the unit, up to 50 characters. It must not match the
    name of another unit in the workspace, ignoring case and surrounding
    spaces. Each and Hour can't be renamed.
    """

    isDefault: bool | None = None
    """
    True to make this unit the default, the unit a cost gets when it's
    created without one. The unit that held the role loses it. False
    isn't accepted: the workspace always has a default, so the role is
    moved by making another unit the default.
    """


