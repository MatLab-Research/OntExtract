# First Login

## Log In

The Docker installation creates an administrator account:

- **Username**: `admin`
- **Password**: `admin123`

Open http://localhost:8765 and select **Login**. In a manual installation, `python init_admin.py` asks for the username and password of the administrator.

![Login page](../assets/images/screenshots/login.png)

### Create an Account

1. Select **Register** in the navigation bar.
2. Enter a username, an email address, and a password. The username has 3 to 20 characters.
3. Select **Create Account**.

The email address is used for password resets.

## Navigation

![Home page after login](../assets/images/screenshots/home-logged-in.png)

| Menu | Contents |
|------|----------|
| **Library** | Sources, Add Source, and Terms |
| **Experiments** | List of experiments |
| **Provenance** | Timeline and graph of recorded activities, shown after login |
| **Linked Data** | Information about the semantic change ontology |
| **Docs** | This documentation |
| **User menu** | Profile and logout, with Admin and Settings for administrators |

The buttons at the top of the home page open the forms for a new term and a new source, the experiment list, and the results overview. The cards below them show the six steps of the [research workflow](../index.md#research-workflow).

## Start a First Analysis

### 1. Create an Anchor Term

1. Go to **Library** > **Terms** and select **Add New Anchor Term**.
2. Search a connected dictionary, or open the **Manual Entry** tab.
3. Complete the form and select **Create Term**.

### 2. Upload a Document

1. Go to **Library** > **Add Source**.
2. Select a PDF file.
3. Select **Upload and Extract Metadata**.
4. Check the metadata and select **Confirm and Save Document**.

### 3. Create an Experiment

1. Go to **Experiments** and select **New Experiment**.
2. Choose **Temporal Evolution** as the type, and choose the focus term.
3. Enter a name and select the documents.
4. Select **Create Experiment**. The Document Pipeline opens.

### 4. Process the Documents

1. Select the process icon of a document.
2. Select **Run Local Tools**.
3. Return to the experiment and open the results.

## Related Guides

- [Manage the Library](../how-to/manage-library.md)
- [Upload Documents](../how-to/upload-documents.md)
- [Create Anchor Terms](../how-to/create-anchor-terms.md)
- [Create Temporal Experiment](../how-to/create-temporal-experiment.md)
