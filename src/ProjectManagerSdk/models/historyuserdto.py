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
class HistoryUserDto:
    """
    The user who made a change in a history.
    """

    id: str | None = None
    """
    The user's resource id, or an empty id when the user can't be found.
    """

    name: str | None = None
    """
    Not set for a history; kept so the response keeps its existing
    fields.
    """

    firstName: str | None = None
    """
    The user's first name.
    """

    lastName: str | None = None
    """
    The user's last name.
    """

    shortName: str | None = None
    """
    The user's short display name.
    """

    initials: str | None = None
    """
    The user's initials, shown when they have no avatar.
    """

    color: str | None = None
    """
    The colour shown behind the user's initials, as a hex code.
    """

    avatarUrl: str | None = None
    """
    The URL of the user's avatar image, if they have one.
    """

    isActive: bool | None = None
    """
    Whether the user is active in the workspace.
    """

    resourceId: str | None = None
    """
    Not set for a history; kept so the response keeps its existing
    fields.
    """

    userId: str | None = None
    """
    The id of the user who made the change, as recorded with it.
    """

    percentWork: float | None = None
    """
    Not set for a history; kept so the response keeps its existing
    fields.
    """


