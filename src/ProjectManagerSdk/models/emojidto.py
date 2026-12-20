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
class EmojiDto:
    """
    An emoji the user adds to or removes from a discussion comment as
    their reaction.
    """

    name: str | None = None
    """
    The emoji's shortcode, including its colons, for example
    ":thumbsup:".
    """


