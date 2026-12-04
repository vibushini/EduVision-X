interview_data = {
    "candidate_name": "Vibushini",
    "interviewer": "",
    "date": "",
    "score": 0,
    "feedback": "",
    "result": "Pending"
}


def get_interview():

    return interview_data


def schedule_interview(
    interviewer,
    date
):

    interview_data["interviewer"] = interviewer
    interview_data["date"] = date

    return interview_data


def add_feedback(
    score,
    feedback
):

    interview_data["score"] = score
    interview_data["feedback"] = feedback

    if score >= 8:

        interview_data["result"] = "Selected"

    elif score >= 5:

        interview_data["result"] = "Hold"

    else:

        interview_data["result"] = "Rejected"

    return interview_data