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
class ProjectCostCommentUpdateDto:
    """
    The new text of a comment on a cost.
    """

    text: str | None = None
    """
    The text that replaces the comment's, in Markdown format. Comments
    are formatted using [Markdown](https://www.markdownguide.org/) and
    users should be aware that HTML embedding is not permitted due to
    the risk of cross-site attacks and other embedding challenges.
    """


