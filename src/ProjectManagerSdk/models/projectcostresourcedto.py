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
class ProjectCostResourceDto:
    """
    The person a project cost is for.
    """

    id: str | None = None
    """
    The unique identifier of the Resource.
    """

    name: str | None = None
    """
    The Resource's display name.
    """

    firstName: str | None = None
    """
    The Resource's first name.
    """

    lastName: str | None = None
    """
    The Resource's last name.
    """

    shortName: str | None = None
    """
    The Resource's short name.
    """

    initials: str | None = None
    """
    The Resource's initials, shown when there is no avatar.
    """

    color: str | None = None
    """
    The colour shown behind the Resource's initials.
    """

    avatarUrl: str | None = None
    """
    The address of the Resource's avatar image.
    """

    email: str | None = None
    """
    The Resource's email address.
    """

    isActive: bool | None = None
    """
    False if the Resource has been deactivated.
    """


