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


from ProjectManagerSdk.models.discussionemoji import DiscussionEmoji
from typing import List
import dataclasses

@dataclasses.dataclass
class ProjectCostCommentDto:
    """
    A comment on a cost. Comments are formatted using
    [Markdown](https://www.markdownguide.org/) and users should be aware
    that HTML embedding is not permitted due to the risk of cross-site
    attacks and other embedding challenges.
    """

    id: str | None = None
    """
    The unique identifier of the comment.
    """

    text: str | None = None
    """
    The text of the comment, in Markdown format.
    """

    authorId: str | None = None
    """
    The unique identifier of the user who wrote the comment.
    """

    authorName: str | None = None
    """
    The name of the user who wrote the comment, or null if they are no
    longer in the workspace.
    """

    createDate: str | None = None
    """
    When the comment was written.
    """

    modifyDate: str | None = None
    """
    When the comment's text was last changed; the same as the create
    date if it never has been. Emoji reactions don't change it.
    """

    emoji: List[DiscussionEmoji] | None = None
    """
    The emoji reactions to the comment, each with the users who reacted
    with it. Empty if there are none.
    """


