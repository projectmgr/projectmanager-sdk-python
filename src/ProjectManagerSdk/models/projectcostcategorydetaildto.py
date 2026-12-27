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
class ProjectCostCategoryDetailDto:
    """
    A workspace category for project costs, with the roles it holds in
    the workspace. Returned by the category endpoints for the category
    picker and editor; a cost's own category carries only its id, name
    and colour.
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

    isDefault: bool | None = None
    """
    True if this is the category a cost gets when it's created without
    one. Exactly one category in the workspace is the default.
    """

    isResourceDefault: bool | None = None
    """
    True if this is the category new resource costs get. Exactly one
    category in the workspace is the resource default.
    """

    isSystem: bool | None = None
    """
    True for "No Category", which every workspace has. It can't be
    renamed or deleted, but it can be given a colour and made the
    default or the resource default. A deleted category's costs, and any
    default it held, move to it.
    """


