def get_candidate_profile(
    dashboard_data
):

    return {

        "candidate_name":
            "Vibushini",

        "resume_score":
            dashboard_data["resume_score"],

        "ats_score":
            dashboard_data["ats_score"],

        "skills":
            dashboard_data["skills"],

        "recommended_jobs":
            dashboard_data["recommended_jobs"],

        "applications":
            dashboard_data["applications"],

        "status":
            "Pending Review"
    }