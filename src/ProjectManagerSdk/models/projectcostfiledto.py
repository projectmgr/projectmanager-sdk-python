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
class ProjectCostFileDto:
    """
    A file attached to a project cost.
    """

    id: str | None = None
    """
    The unique identifier of the file.
    """

    name: str | None = None
    """
    The name of the file.
    """

    url: str | None = None
    """
    The address to download the file from.
    """

    createDate: str | None = None
    """
    When the file was attached.
    """

    fileType: str | None = None
    """
    The type of the file.
    """

    fileTypeLabel: str | None = None
    """
    A readable label for the type of the file.
    """

    size: int | None = None
    """
    The size of the file, in bytes.
    """


