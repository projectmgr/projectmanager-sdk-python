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


from ProjectManagerSdk.models.historydatadto import HistoryDataDto
from ProjectManagerSdk.models.historyuserdto import HistoryUserDto
from typing import List
import dataclasses

@dataclasses.dataclass
class EntityHistoryDto:
    """
    One line of an item's change history: what changed, how, who changed
    it and when.
    """

    id: int | None = None
    """
    The line's id, unique within one history. Lines worked out from
    events rather than stored, such as a project cost's, have negative
    ids.
    """

    type: str | None = None
    """
    What changed: the field or part of the item, such as name, quantity
    or tag.
    """

    action: str | None = None
    """
    How it changed, such as created, changed, added, removed, deleted or
    restored.
    """

    data: HistoryDataDto | None = None
    """
    The values before and after the change.
    """

    modifier: HistoryUserDto | None = None
    """
    The user who made the change.
    """

    date: str | None = None
    """
    When the change was made, in UTC.
    """

    applicationName: str | None = None
    """
    The application that made the change, when it was made through the
    API.
    """

    tokenId: str | None = None
    """
    The id of the API key that made the change, when it was made through
    the API.
    """

    tokenName: str | None = None
    """
    The name of the API key that made the change, when it was made
    through the API.
    """


