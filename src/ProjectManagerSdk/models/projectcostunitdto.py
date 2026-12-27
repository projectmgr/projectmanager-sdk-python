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
class ProjectCostUnitDto:
    """
    A workspace unit of measure for project costs, such as Each, Hour or
    Day.
    """

    id: str | None = None
    """
    The unique identifier of the unit.
    """

    name: str | None = None
    """
    The name of the unit.
    """


