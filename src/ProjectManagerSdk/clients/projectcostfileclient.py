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
from ProjectManagerSdk.models.projectcostfiledto import ProjectCostFileDto
from typing import List
from ProjectManagerSdk.tools import remove_empty_elements
import dataclasses
import json
import dacite

class ProjectCostFileClient:
    """
    API methods related to ProjectCostFile
    """
    from ProjectManagerSdk.projectmanagerclient import ProjectManagerClient

    def __init__(self, client: ProjectManagerClient):
        self.client = client

    def retrieve_project_cost_files(self, projectCostId: str) -> AstroResult[List[ProjectCostFileDto]]:
        """
        Retrieve the files attached to a cost, oldest first. Files that
        have been deleted, or that failed the virus scan, are left out.
        A closed Project's cost files can still be retrieved.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        """
        path = f"/api/data/project-costs/{projectCostId}/files"
        queryParams = {}
        result = self.client.send_request("GET", path, None, queryParams, None)
        if result.status_code >= 200 and result.status_code < 300:
            data = []
            for dict in json.loads(result.content)['data']:
                data.append(dacite.from_dict(data_class=ProjectCostFileDto, data=dict))
            return AstroResult[List[ProjectCostFileDto]](None, True, False, result.status_code, data)
        else:
            response = AstroResult[List[ProjectCostFileDto]](None, False, True, result.status_code, None)
            response.load_error(result)
            return response

    def upload_project_cost_file(self, projectCostId: str, fileName: str) -> AstroResult[ProjectCostFileDto]:
        """
        Uploads a file and attaches it to a cost. The file is stored in
        the Project's default folder. When you upload a File, please
        allow a few moments for the File to be processed and verified.
        ProjectManager may reject File uploads that contain problems
        such as malware. Once a File has completed the upload process,
        you may retrieve it using the DownloadFile API.

        Parameters
        ----------
        projectCostId : str
            The unique identifier of the cost
        fileName : str
            The full path of a file to upload to the API
        """
        path = f"/api/data/project-costs/{projectCostId}/files"
        queryParams = {}
        result = self.client.send_request("POST", path, None, queryParams, fileName)
        if result.status_code >= 200 and result.status_code < 300:
            data = dacite.from_dict(data_class=ProjectCostFileDto, data=json.loads(result.content)['data'])
            return AstroResult[ProjectCostFileDto](None, True, False, result.status_code, data)
        else:
            response = AstroResult[ProjectCostFileDto](None, False, True, result.status_code, None)
            response.load_error(result)
            return response
