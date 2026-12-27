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

from ProjectManagerSdk.models.astroresult import AstroResult
from ProjectManagerSdk.models.emojidto import EmojiDto
from ProjectManagerSdk.models.projectcostcommentcreatedto import ProjectCostCommentCreateDto
from ProjectManagerSdk.models.projectcostcommentdto import ProjectCostCommentDto
from ProjectManagerSdk.models.projectcostcommentupdatedto import ProjectCostCommentUpdateDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostCommentClient:
    """
    API methods related to ProjectCostComment
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def retrieve_project_cost_comments(self, projectCostId: str) -> AstroResult[List[ProjectCostCommentDto]]:
        """
        Retrieve every comment written about a cost, oldest first. A
        closed Project's cost comments can still be retrieved.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        """
        path = f"/api/data/project-costs/{projectCostId}/comments"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostCommentDto, data=dict))
            return AstroResult[List[ProjectCostCommentDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostCommentDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def create_project_cost_comment(self, projectCostId: str, body: ProjectCostCommentCreateDto) -> AstroResult[ProjectCostCommentDto]:
        """
        Adds a Markdown-formatted comment to a cost. Comments are
        formatted using [Markdown](https://www.markdownguide.org/) and
        users should be aware that HTML embedding is not permitted due
        to the risk of cross-site attacks and other embedding
        challenges.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost being commented upon
        body : ProjectCostCommentCreateDto
            The Markdown-formatted text of the comment
        """
        path = f"/api/data/project-costs/{projectCostId}/comments"
        queryParams = {}
        result = self.client.send_request("POST", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostCommentDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostCommentDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostCommentDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def update_project_cost_comment(self, commentId: str, body: ProjectCostCommentUpdateDto) -> AstroResult[object]:
        """
        Replaces the text of a comment on a cost. Only the comment's
        author can change it. Comments are formatted using
        [Markdown](https://www.markdownguide.org/) and users should be
        aware that HTML embedding is not permitted due to the risk of
        cross-site attacks and other embedding challenges.

        Parameters
        ----------
        commentId : str
            The unique identifier of the comment
        body : ProjectCostCommentUpdateDto
            The new Markdown-formatted text of the comment
        """
        path = f"/api/data/project-costs/comments/{commentId}"
        queryParams = {}
        result = self.client.send_request("PUT", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def remove_project_cost_comment(self, commentId: str) -> AstroResult[object]:
        """
        Removes a comment from a cost. Only the comment's author can
        remove it.

        Parameters
        ----------
        commentId : str
            The unique identifier of the comment
        """
        path = f"/api/data/project-costs/comments/{commentId}"
        queryParams = {}
        result = self.client.send_request("DELETE", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def add_project_cost_comment_emoji(self, commentId: str, body: EmojiDto) -> AstroResult[object]:
        """
        Adds the user's emoji reaction to a comment on a cost, such as
        ":thumbsup:" to like it. Adding an emoji the user has already
        reacted with changes nothing.

        Parameters
        ----------
        commentId : str
            The unique identifier of the comment
        body : EmojiDto
            The shortcode of the emoji, including its colons
        """
        path = f"/api/data/project-costs/comments/{commentId}/emoji"
        queryParams = {}
        result = self.client.send_request("POST", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def remove_project_cost_comment_emoji(self, commentId: str, body: EmojiDto) -> AstroResult[object]:
        """
        Removes the user's emoji reaction from a comment on a cost.
        Removing an emoji the user hasn't reacted with changes nothing.

        Parameters
        ----------
        commentId : str
            The unique identifier of the comment
        body : EmojiDto
            The shortcode of the emoji, including its colons
        """
        path = f"/api/data/project-costs/comments/{commentId}/emoji"
        queryParams = {}
        result = self.client.send_request("DELETE", path, remove_empty_elements(dataclasses.asdict(body)), queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=object, data=json.loads(result.content)['data'])
            return AstroResult[object](None, True, False, result.status_code, data)
        else:
            response = AstroResult[object](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
