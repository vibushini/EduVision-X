applications = []


def add_application(
    company,
    role
):

    application = {
        "company": company,
        "role": role,
        "status": "Applied"
    }

    applications.append(
        application
    )

    return application


def get_applications():

    return applications


def update_application(
    company,
    status
):

    for app in applications:

        if app["company"] == company:

            app["status"] = status

            return app

    return {
        "error": "Application not found"
    }