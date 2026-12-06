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
class ProjectCostCategoryDto:
    """
    A workspace category for project costs, such as Materials or Travel.
    """

    id: str | None = None
    """
    The unique identifier of the category.
    """

    name: str | None = None
    """
    The name of the category.
    """

    colour: str | None = None
    """
    The colour the category is shown in.
    """


