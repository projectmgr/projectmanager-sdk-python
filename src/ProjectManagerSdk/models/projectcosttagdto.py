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
class ProjectCostTagDto:
    """
    A workspace Tag on a project cost. Each cost can have zero, one or
    many tags to help you classify it.
    """

    id: str | None = None
    """
    The unique identifier of the Tag.
    """

    name: str | None = None
    """
    The name of the Tag.
    """

    color: str | None = None
    """
    The color that will be used to represent this Tag visually, in HTML
    RGB syntax such as `#0088FF`.
    """


