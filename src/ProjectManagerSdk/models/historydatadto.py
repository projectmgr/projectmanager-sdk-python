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
class HistoryDataDto:
    """
    The values a history line records.
    """

    from: object | None = None
    """
    The value before the change, or null when there was none.
    """

    to: object | None = None
    """
    The value after the change, or null when there is none.
    """

    type: object | None = None
    """
    Extra detail some lines carry, such as the date of the project
    version a restore went back to.
    """


